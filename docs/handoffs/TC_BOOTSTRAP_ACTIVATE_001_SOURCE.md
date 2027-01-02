# TC-BOOTSTRAP-ACTIVATE-001 — INTELLECT source-side cross-binding

Status: **candidate, pending protected T3 review and source-side admission; destination remains inactive.**

## Scope and authority

This is Gate 3 of [TC-BOOTSTRAP-CLOSE-001](../TC_BOOTSTRAP_CLOSE_001.md) and [TC-REPO-ACCEPT-001](https://github.com/grandchallenge/TROVE-CURATA/blob/3b14eb219f5f755ebd3e48494fa04797d304a1f2/docs/TC_REPO_ACCEPT_001.md). It records the already completed source closure, prospective historical remedy, destination acceptance and corresponding two-sided readback. It is a successor record, not a rewrite of the historical bootstrap records. It does not itself activate the destination. The protected source and destination records must cross-bind and be read back before the activation gate can close.

## Exact protected evidence

| Subject | Identity |
|---|---|
| INTELLECT protected main observed for this candidate | `1ff1633b61d3cb2eab3fd2afd2fb5865d50ede9c` |
| Historical source closure [PR 69](https://github.com/grandchallenge/INTELLECT/pull/69) protected merge | `041f7d9b1c85e157a651bcf3edf07c7499185b00` |
| Source closure record blob (same as imported source copy) | `ebb2e6c470748bb58daed0eff0b9af1e553c9c1a` |
| Source canonical closure SHA-256 | `ec871730221523a55e09c81b7e81d785284e4b181ec84ac65480962c9f8dee27` |
| Prospective source remedy [PR 71](https://github.com/grandchallenge/INTELLECT/pull/71) protected merge | `08a3044e0363fa932012fa642ea15d9153ba876b` |
| Source remedy record blob | `ac7dadc7db8f1d7ee78dd906bba864a069df1751` |
| TROVE-CURATA protected main observed for this candidate | `3b14eb219f5f755ebd3e48494fa04797d304a1f2` |
| Destination [PR 1](https://github.com/grandchallenge/TROVE-CURATA/pull/1) protected merge | `aafeecc058cb47d83625ca0a7d37aa2398e07714` |
| Destination authorized candidate head/tree | `8ecedda6d778a039b09578a0997dad812835f0ff` / `abbb5fdf172e88face2fbadf2b5d8064a0d33f45` |
| Destination acceptance record blob | `154c00678696442ecd9e60ed5cd44d954434b6a4` |
| Destination canonical acceptance SHA-256 | `c12e23d789d0f6e58d3b6dff17662c0d61d21794b4e997f56e888bfe7f32ddf7` |
| Import inventory (92) SHA-256 | `ad2803363071e7402cdaa48b3d39062a0efcaac2e53eac69ab76a93001484d6d` |
| Destination mapping SHA-256 | `52a5c0d534d281ff8c562a6f8ca2321e337d183e868ad328a87eec6605fe0b45` |

The source closure's historical missing T3 records remain explicitly unsatisfied; the later prospective remedy is not a retrospective relabelling. The [source remedy executor receipt](https://github.com/grandchallenge/INTELLECT/pull/71#issuecomment-5383546879) binds its exact-head disposition and protected readback. The [destination Adversary finding](https://github.com/grandchallenge/TROVE-CURATA/pull/1#issuecomment-5425046191), [Referee finding](https://github.com/grandchallenge/TROVE-CURATA/pull/1#issuecomment-5425048629), [Human Steward disposition](https://github.com/grandchallenge/TROVE-CURATA/pull/1#issuecomment-5431639602) and [non-author executor and two-sided receipt](https://github.com/grandchallenge/TROVE-CURATA/pull/1#issuecomment-5431663392) establish the historical acceptance, not activation. Fresh GitHub comparison confirms those merges are ancestors of the observed protected heads; the exact closure, remedy and acceptance blobs were read at those current heads.

Historical native workflow readback: [source closure validation](https://github.com/grandchallenge/INTELLECT/actions/runs/32608639805/job/97117805839) succeeded; [destination replay](https://github.com/grandchallenge/TROVE-CURATA/actions/runs/33018073773/job/98341379522) succeeded. The source receipt records four post-merge workflows passed; the destination receipt records 6/6 post-merge checks and replay of Fixtures 001–005. These are historical evidence, not a new test execution or a new authorization.

## Prospective execution and closure

Effective protected authority schedule blob `28f38a5e6c0c0da802e6838ab23ad3a3f60ccb59`, directive [GI-STEWARD-0003](../../governance/steward_directives/GI-STEWARD-0003.md), applies to prospective exact-subject logical audit passes; historical gates remain unchanged. This is a T3 repository-boundary operation, not routine editing. No prior authorization is reused as activation authority.

1. Admit this source-side cross-binding through ordinary protected review and exact-head checks; retain the exact protected source cross-binding merge and record identity.
2. Prepare the destination-side successor `TC-BOOTSTRAP-ACTIVATE-001` binding the source closure/remedy and source cross-binding protected merge, destination acceptance merge, record hashes and replay evidence. The destination candidate must preserve the immutable snapshot, use the active authority schedule, and maintain the nonclaims below. Record distinct role-scoped read-only Adversary and Referee findings, the required exact-packet Human Steward disposition, and the protected-merge evidence. Do not infer it from an account login, ordinary GitHub approval, historical authorization or green tests.
3. Read back both protected branches: exact cross-binding records and their protected inclusion, original acceptance/closure/remedy blob identities and replay evidence, no contradictory activation or authority drift. Only after the two-sided gate is closed may the destination be recorded active and the next bounded synthetic/retained-data implementation `TC-FIXTURE-006` begin there. INTELLECT retains bootstrap history, replay, constitutional authority and prospective documentary correction, never a second implementation authority. No redundant bootstrap replay or dispatch is required solely to manufacture evidence.

The source-side record is inactive until the destination successor and final two-sided readback satisfy the governing contract. This candidate confers no Human Steward authorization, fixture authorization, production-semantic activation, corpus admission, rejection, retention, deletion, suppression, canonical selection, privacy, legality, rights, contamination, quality, training fitness, release, certification, publication or commercial authority. Providers, classifiers, metrics, thresholds, Passports and manifests remain non-authoritative. AETHER remains a future nonblocking projection. No historical snapshot bytes change.
