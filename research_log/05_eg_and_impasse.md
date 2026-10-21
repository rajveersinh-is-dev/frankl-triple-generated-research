# Phase 7/8 — EG Computation Results and Intersection-Avg Finding

**Date:** 2026-10-21

## EG Computation (bipartite cubic graphs)

Generated random bipartite cubic graphs and checked for power-of-2 cycles:

| n_each | trials | all have pow2 cycle | max min-pow2-cycle |
|--------|--------|---------------------|--------------------|
| 4 | 1968 | 1968/1968 | 4 |
| 5 | 1991 | 1991/1991 | 4 |
| 6 | 1988 | 1988/1988 | 4 |
| 7 | 1989 | 1989/1989 | 8 |
| 8 | 1996 | 1996/1996 | 8 |

**Result:** Every tested bipartite cubic graph has a power-of-2 cycle (4 or 8 at these sizes). No counterexample. Consistent with the conjecture but confirms small cases only (literature already verifies cubic bipartite ≤ 58 vertices via Tranquilli 2026).

**Hardest example found:** n_each=7, N=14, smallest power-of-2 cycle = 8 (no 4-cycle). Adjacency saved in results/eg_exploration.json.

## Intersection-Avg Intermediate Claim (Frankl)

Tested: "Any intersection-closed family F ⊆ 2^[k] containing ∅, [k], and all singletons has average set size ≤ k/2."

| k | trials | best avg | k/2 | over_half |
|---|--------|----------|-----|-----------|
| 2 | 5000 | 1.0000 | 1.0 | 0 |
| 3 | 5000 | 1.5000 | 1.5 | 0 |
| 4 | 5000 | 2.0000 | 2.0 | 0 |
| 5 | 5000 | 2.4762 | 2.5 | 0 |
| 6 | 5000 | 2.9667 | 3.0 | 0 |
| 7 | 5000 | 3.2727 | 3.5 | 0 |

**Result:** No violation found. Tight case: F = all 2^[k] subsets gives avg = k/2 exactly.

**Critical realization:** avg |S| ≤ k/2  ⇔  average element-degree ≤ |F|/2  ⇒  some element has degree ≤ |F|/2. The last is intersection-closed Frankl, which is EQUIVALENT to union-closed Frankl (OPEN). Moreover avg ≤ k/2 is a STRENGTHENING (average, not just minimum). So this intermediate claim is at least as hard as Frankl — no free lunch. No proof route found.

## Summary of Impasse

- **Frankl:** Open, ~50 papers, easy cases done (doubletons, largest≤7, m≤50). My 3-generator computation (avg generator-containment ≤ 1/2 on 16000+ families) is strong evidence but unproven; proving it is as hard as Frankl.
- **EG:** Open (bipartite cubic). Computation confirms small cases; no proof route.

**Honest conclusion:** Neither conjecture is resolved. No novel theorem proved. This is unresolved research with documented computational leads. Per Rule 1.4 and the termination conditions, I will report this honestly rather than force a claim.
