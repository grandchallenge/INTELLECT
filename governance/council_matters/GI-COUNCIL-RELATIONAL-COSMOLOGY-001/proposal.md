# Can one law give us space, matter and accelerated expansion?

**GCL-RC-001 · Relational Cosmology · Council proposal, revision 1 · 1 January 2027**

Imagine six points with no positions. Each can recognize its neighbours. Each reports exactly two. Is it possible to travel from any point to any other?

```mermaid
graph LR
    subgraph One["One connected world"]
    A --- B --- C
    C --- D --- E
    E --- F --- A
    end
    subgraph Two["Two disconnected worlds"]
    G --- H --- I --- G
    J --- K --- L --- J
    end
```

Every point told the truth. The missing fact is whether the paths close too soon. If a proposed microscopic law rewards only the number of neighbours, these worlds tie. Even the existence of one connected space needs an explanation.

## Decision sought

Recommend a bounded foundational investigation under existing GCL authority. Ask whether a single microscopic rule on relations can force a common dynamical geometry, a stable ground state that drives accelerated expansion, and mobile excitations that gravitate like cold matter. Retain rigorous obstructions as first-class results. No claim about our universe follows from the examples. Council advice carries no spending, deployment, certification or reserved activation authority.

## What would count as an answer?

Specify once a configuration space, a relabeling-invariant evolution or action, allowed initial states, parameters, observables and a coarse-graining map. Count every parameter, symmetry, clock, background, choice of measure and boundary condition as an input. A single expression with independently inserted dark components fails the test.

Distinguish three claims. **Existence** requires one controlled solution. **Necessity** requires every admissible stable low-energy limit in a stated class to share the result, up to declared equivalences. A typicality claim instead requires a specified measure and a probability bound. **Physical relevance** requires quantitative predictions that survive observations. For a necessity claim, one admissible counterexample suffices.

The earlier [ATG construction](https://github.com/grandchallenge/MATH-PROGRAMME/blob/089be01753d5b09d7e920fe226a5846b19ecbcac/research/atg-001/topology.md) begins with a chosen hidden graph and asks what observations recover it. Here the graph itself must be selected by a law. Treat that earlier proof as working research. Neither a capacity nor a count of bits supplies physical energy by definition.

## First experiment · What can a local rule see?

On all simple undirected graphs with $n$ labeled sites take the dimensionless score

$$
H(G)=\sum_v (\deg_G(v)-2)^2.
$$

We supplied the number two. A ring is consequently a calibration example for emergent connectivity, with a strong bias toward one-dimensional structure. For $n\ge3$ the minimum is zero. Following successive unused edges proves every connected component of a minimizer is a cycle. Six sites give 60 labeled rings and 10 labeled pairs of triangles. The second count divides the 20 choices of a first triple by two.

**A stronger obstruction.** Let a score be a sum of the same function of each rooted, induced graph ball of fixed integer radius $r$. Put $m\ge 2r+3$. A ring on $2m$ vertices and two disjoint rings on $m$ vertices give the very same multiset of rooted balls. Each ball is a path with its root in the middle. If the long ring minimizes the score, so does the disconnected competitor. This holds for every such function, including size-dependent weights at fixed total size. It does not rule out dynamical selection, additional fields or observables whose range grows with size.

**How common is the failure?** Give each labeled minimum equal weight. Write $A_n$ for their count. Choose the other members of the cycle containing site zero, arrange them up to reversal, and count the remainder independently. Thus $A_0=1$, $A_1=A_2=0$ and

$$
A_n=\sum_{k=3}^n {n-1\choose k-1}\frac{(k-1)!}{2}A_{n-k}.
$$

| Sites | Connected minima as a percentage of labeled minima |
|---:|---:|
| 6 | 85.714 |
| 12 | 57.115 |
| 30 | 34.981 |
| 100 | 18.879 |

There is a simple limit proof. For each $3\le k<n/2$ the number of two-cycle configurations of lengths $k,n-k$ divided by the single-ring count is $n/[2k(n-k)]\ge 1/(2k)$. These disjoint alternatives already give a divergent harmonic sum. The connected fraction tends to zero. This measure is a deliberate control. It is neither a dynamical prediction nor uniform over isomorphism classes.

## The other obstruction · Can the ground state gravitate?

Two clocks recording only energy differences cannot tell whether a common offset was added to every energy level. At fixed external volume $V$, replacing a quantum Hamiltonian by $H+\lambda V I$ changes unitary evolution only by a common phase. But the ground energy changes by $\lambda V$, and the pressure inferred from a differentiable family of volumes shifts by $-\lambda$. A dynamical volume operator need not be scalar. That distinction is a possible source of new observations.

For conserved excitation number $N$, the control $E=\varepsilon N+\lambda V$ yields $\rho=\varepsilon N/V+\lambda$ and $p=-\lambda$. This reproduces the desired background by construction. It earns no discovery credit. Require a mechanism fixing or cancelling the offset, a stability analysis under corrections, and dynamics that actually couple the residual stress to gravity. An energy proportional to volume in a fixed box proves no acceleration.

## Research map

| Track | Deliverable | Decisive challenge |
|---|---|---|
| RC-01 · Foundations | A rule on relations with explicit units and an inventory of inputs | Remove labels and detect any encoded target graph, dimension or preferred metric |
| RC-02 · Geometry | Derive connected locality and compare distance inferred by two different probes across growing sizes | Reject disconnected ties, probe dependence or a dimension seen only at one size |
| RC-03 · Energy | Derive a measurable work law for variations of the relational state | Rescale the score and shift its zero. Identify what fixes the units and offset |
| RC-04 · Excitations | Derive lifetime, dispersion, transport, dilution and pressure from the same rule | Compare conserved modes, forced response and decaying memory. Test clustering and collision transport |
| RC-05 · Vacuum | Compute a stable ground-state stress and its response to scale | Test the offset ambiguity, sign, magnitude and sensitivity to short-distance corrections |
| RC-06 · Gravity | Derive a common causal metric, backreaction and conserved total source | Compare free fall and lensing, test stability and recover the weak-field limit |
| RC-07 · Cosmology | Freeze predictions before comparison with independent data | Compare expansion, microwave anisotropies, growth, lensing and merging clusters against a matched standard cosmology |

Use SCC and ATG to identify simultaneous constraints. Use CSM to decide which slow modes survive elimination. Test consistency between scales with sheaf-theoretic renormalisation. Use condensed mathematics and QFT-COND when completing spaces of observables or taking continuum limits. Compare the HCQG and holographic proposals against the common-metric test. These are sources of methods, with no assumption that a result transfers between programmes.

## Evidence ladder and next assignment

Advance claims separately through a consistent rule, emergent space, mobile excitations, dynamical backreaction, a common vacuum and matter origin, established gravitational and cosmological limits, and a discriminating prediction. Present position is a negative control at the first level. No physical milestone has been passed.

**WP01 · Fixed before further experiments.** Test whether a local transport process can distinguish the tied rings. For continuous-time unit-rate hopping along each incident edge, use the graph Laplacian $L$. Compare the mean return probability $\mathrm{tr}(e^{-tL})/(2m)$ on the matched pair above. Derive the earliest nonzero Taylor coefficient of their difference and bound its size at fixed time and at times proportional to $m^2$. Check $m=5,8,16,32$ by exact walk counts and the cycle spectrum. Preserve ties and discrepancies. The clock and probe are supplied. A detector of connectivity does not select a connected ground state.

**WP02 · Selection.** Only after WP01, couple a justified local mediator to the graph. Derive its effective energetic contribution, compare both signs and all cycle partitions, and bound the competition with multiplicity under an explicit measure. Reject a rule that rewards the desired connectivity by fiat. If it fails, record which assumption fails. No large simulation or cosmological fit is warranted yet.

**Custody.** GCL Mathematics Programme coordinates the scientific work. Route substantive proofs to MATHSOLVE and any certification to MATHCERT under their current rules. Keep proposal, results, controls and corrections linked to this docket. Reopen affected reviews if the subject changes. Use existing local CPU capacity. No paid resources, external commitments or claims of discovery.

## Revision record

The initial conjecture combined a mechanism with a claim of inevitability. Revision 1 separates existence, typicality and necessity, replaces recovery of an engineered graph with a selection test, and treats the two-term energy functional as a negative control. A finite local law now faces an explicit family of indistinguishable competitors. The observational programme waits for an actual stress tensor and causal dynamics.

## Reading route

- [Quantum Graphity](https://arxiv.org/abs/0801.0861) supplies a comparison for the emergence of locality from graph degrees of freedom.
- [Gravity in a Bose–Einstein condensate](https://arxiv.org/abs/0807.4910) illustrates why an effective metric and realistic long-range gravity are separate achievements.
- [Purely kinetic k-essence](https://arxiv.org/abs/astro-ph/0402316) supplies a benchmark for unified background behaviour and sound speed.
- [The cosmological constant](https://arxiv.org/abs/astro-ph/0004075) gives context for the vacuum-energy ambiguity.

## Reproduce the control

Run the following with Python 3 and assertions enabled. The brute-force check examines every one of the 32,768 six-site graphs independently of the recurrence.

```python
from math import comb, factorial
from itertools import combinations

# Count all labeled simple 2-regular graphs by the cycle containing vertex 0.
A = [1, 0, 0]
for n in range(3, 101):
    A.append(sum(comb(n-1,k-1)*(factorial(k-1)//2)*A[n-k]
                 for k in range(3,n+1)))
    if n in (6, 12, 30, 100):
        print(n, round(100*(factorial(n-1)//2)/A[n], 3))

# Independent enumeration of all 2^15 graphs on six labeled sites.
E = list(combinations(range(6), 2))
hist = {}
for mask in range(1 << len(E)):
    adj = [set() for _ in range(6)]
    for bit, (u,v) in enumerate(E):
        if mask >> bit & 1:
            adj[u].add(v)
            adj[v].add(u)
    if sum((len(s)-2)**2 for s in adj):
        continue
    seen = {0}
    for _ in range(5):
        seen = seen.union(*(adj[i] for i in seen))
    hist[len(seen)] = hist.get(len(seen), 0) + 1
assert hist == {3:10, 6:60} and A[6] == 70
print(hist)
```
