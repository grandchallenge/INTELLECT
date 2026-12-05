from __future__ import annotations

import unittest
from copy import deepcopy

from grand_intellect.aether import AetherHttpFabric, AetherTransportError
from grand_intellect.model import IntellectEvent

SCHEMA = {"version": "intellect_v0", "digest": "a" * 64}
RECEIPT = {
    "schema_ref": SCHEMA,
    "schema_ref_was_implicit": False,
    "prior_cut": {"entry_count": 0, "last_element": None, "prefix_digest": "b" * 64},
    "committed_cut": {"entry_count": 8, "last_element": 817, "prefix_digest": "c" * 64},
    "appended": 8,
    "idempotent_replay": False,
}


class FakeTransport:
    def __init__(self, capabilities: list[str] | None = None) -> None:
        self.capabilities = capabilities or [
            "resource_limits_v1",
            "pagination_v1",
        ]
        self.receipt = deepcopy(RECEIPT)
        self.calls: list[tuple[str, str, dict | None, dict[str, str]]] = []

    def __call__(
        self,
        method: str,
        url: str,
        payload: dict | None,
        headers: dict[str, str],
    ) -> dict:
        self.calls.append((method, url, payload, headers))
        if url.endswith("/v1/status"):
            return {"capabilities": self.capabilities}
        if url.endswith("/v1/append"):
            return deepcopy(self.receipt)
        if "/v1/history/page" in url:
            return {
                "page": {
                    "offset": 0,
                    "limit": 500,
                    "total": 0,
                    "next_offset": None,
                },
                "datoms": [],
            }
        raise AssertionError(f"unexpected URL: {url}")


class PagedHistoryTransport(FakeTransport):
    def __init__(self) -> None:
        super().__init__()
        first = IntellectEvent(
            event_id="event-first",
            event_type="work_package.chartered",
            work_package_id="WP-HISTORY",
            actor="human_steward",
            payload={
                "title": "First",
                "purpose": "p",
                "scope": "s",
                "acceptance_criteria": ["a"],
            },
            occurred_at="2099-01-01T00:00:00+00:00",
        )
        second = IntellectEvent(
            event_id="event-second",
            event_type="alternative.registered",
            work_package_id="WP-HISTORY",
            actor="possibility_minder",
            payload={
                "alternative_id": "A",
                "summary": "Second",
                "mechanism": "m",
                "assumptions": ["x"],
                "discriminating_test": "t",
            },
            occurred_at="2000-01-01T00:00:00+00:00",
        )
        temporary = AetherHttpFabric(
            "http://aether.test",
            bearer_token="secret",
            namespace="test",
            schema_ref=SCHEMA,
            transport=self,
        )
        self.pages = [temporary._event_datoms(first), temporary._event_datoms(second)]

    def __call__(
        self,
        method: str,
        url: str,
        payload: dict | None,
        headers: dict[str, str],
    ) -> dict:
        self.calls.append((method, url, payload, headers))
        if url.endswith("/v1/status"):
            return {"capabilities": self.capabilities}
        if "offset=0" in url:
            return {
                "page": {
                    "offset": 0,
                    "limit": 500,
                    "total": 16,
                    "next_offset": 8,
                },
                "datoms": self.pages[0],
            }
        if "offset=8" in url:
            return {
                "page": {
                    "offset": 8,
                    "limit": 500,
                    "total": 16,
                    "next_offset": None,
                },
                "datoms": self.pages[1],
            }
        raise AssertionError(f"unexpected URL: {url}")


class AetherAdapterTests(unittest.TestCase):
    def test_preflight_and_append_shape(self) -> None:
        transport = FakeTransport()
        fabric = AetherHttpFabric(
            "http://aether.test",
            bearer_token="secret",
            namespace="intellect-test",
            schema_ref=SCHEMA,
            transport=transport,
        )
        event = IntellectEvent(
            event_type="work_package.chartered",
            work_package_id="WP-1",
            actor="human_steward",
            payload={"title": "Test"},
            idempotency_key="charter:WP-1",
        )
        receipt = fabric.append([event])
        self.assertEqual(receipt.cut, 8)
        self.assertEqual(receipt.journal_cut.last_element, 817)
        self.assertEqual(receipt.journal_cut.prefix_digest, "c" * 64)
        self.assertFalse(receipt.replayed)
        self.assertEqual(len(transport.calls), 2)
        _, _, payload, headers = transport.calls[1]
        assert payload is not None
        self.assertEqual(headers["X-Aether-Namespace"], "intellect-test")
        self.assertEqual(payload["idempotency_key"], "charter:WP-1")
        self.assertEqual(len(payload["datoms"]), 8)
        self.assertTrue(all(datom["op"] == "Assert" for datom in payload["datoms"]))
        self.assertTrue(
            all("String" in datom["value"] for datom in payload["datoms"])
        )
        self.assertTrue(
            all(
                datom["provenance"]["schema_version"] == SCHEMA["version"]
                for datom in payload["datoms"]
            )
        )

    def test_native_replay_preserves_cut(self) -> None:
        transport = FakeTransport()
        fabric = AetherHttpFabric(
            "http://aether.test", bearer_token="test", namespace="test",
            schema_ref=SCHEMA, transport=transport,
        )
        event = IntellectEvent(event_type="observation", work_package_id="WP",
                              actor="observer", payload={}, idempotency_key="same")
        first = fabric.append([event])
        transport.receipt["idempotent_replay"] = True
        replay = fabric.append([event])
        self.assertTrue(replay.replayed)
        self.assertEqual(first.journal_cut, replay.journal_cut)
        self.assertEqual(first.event_ids, replay.event_ids)

    def test_malformed_or_foreign_receipt_rejected(self) -> None:
        event = IntellectEvent(event_type="observation", work_package_id="WP",
                              actor="observer", payload={})
        for field, value in (
            ("committed_cut", 8),
            ("committed_cut", {"entry_count": 8, "last_element": 817, "prefix_digest": "broken"}),
            ("committed_cut", {"entry_count": True, "last_element": 817, "prefix_digest": "c" * 64}),
            ("schema_ref", {"version": "wrong", "digest": "a" * 64}),
            ("schema_ref_was_implicit", True),
            ("idempotent_replay", "false"),
            ("appended", 7),
            ("prior_cut", {"entry_count": 1, "last_element": 7, "prefix_digest": "b" * 64}),
        ):
            with self.subTest(field=field, value=value):
                transport = FakeTransport()
                transport.receipt[field] = value
                fabric = AetherHttpFabric(
                    "http://aether.test", bearer_token="test", namespace="test",
                    schema_ref=SCHEMA, transport=transport,
                )
                with self.assertRaisesRegex(AetherTransportError, "reconcile journal"):
                    fabric.append([event])

    def test_unbound_schema_rejected(self) -> None:
        with self.assertRaises(ValueError):
            AetherHttpFabric("http://aether.test", bearer_token="test",
                             namespace="test", schema_ref={"version": "intellect_v0"})

    def test_missing_capability_fails_closed(self) -> None:
        transport = FakeTransport(capabilities=["pagination_v1"])
        fabric = AetherHttpFabric(
            "http://aether.test",
            bearer_token="secret",
            namespace="intellect-test",
            schema_ref=SCHEMA,
            transport=transport,
        )
        with self.assertRaises(AetherTransportError):
            fabric.preflight()

    def test_history_uses_page_info_and_preserves_journal_order(self) -> None:
        transport = PagedHistoryTransport()
        fabric = AetherHttpFabric(
            "http://aether.test",
            bearer_token="secret",
            namespace="intellect-test",
            schema_ref=SCHEMA,
            transport=transport,
        )
        events = fabric.history("WP-HISTORY")
        self.assertEqual(
            [event.event_id for event in events], ["event-first", "event-second"]
        )
        self.assertEqual(events[0].payload["title"], "First")


if __name__ == "__main__":
    unittest.main()
