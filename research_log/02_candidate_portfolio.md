# Phase 2 — Candidate Discovery and Portfolio

**Date:** 2026-10-21

## Candidate Portfolio

Each candidate includes: precise statement, status, significance, attack route, and an honest score (0-10) across six criteria.

### Candidate 1 — Erdős–Gyárfás Conjecture (Graph Theory)
**Statement:** Every finite simple graph with minimum degree ≥ 3 contains a simple cycle whose length is a power of 2.
**Source:** Erdős & Gyárfás (1995); Erdős Problem #64; Wikipedia; UCSD Erdős Problems site.
**Status:** OPEN. Verified open across Wikipedia, UCSD Erdős problems, multiple 2024–2026 papers.
**Known true for:** 3-connected cubic planar graphs (Heckman–Krakovski 2013); planar claw-free graphs (Daniel–Shauger 2001); K_{1,m}-free graphs with degree constraints (Shauger 1998); avg-degree exponential in iterated log n (Sudakov–Verstraëte 2008). Verified computationally for all graphs ≤ 30 vertices (SAT), cubic bipartite ≤ 58 vertices (Tranquilli 2026, arXiv:2608.02675).
**Open for:** general graphs, bipartite cubic graphs.
**Significance:** High — Erdős prize ($100 proof / $50 counterexample), central in cycle-structure graph theory.
**Attack routes:** (a) structural proof for a new graph class; (b) cycle-space / linear algebra over GF(2); (c) minimal counterexample + ear decomposition; (d) computational search for counterexample.
**Scores:** Significance 8, Originality 5, Attack route 4, Conceptual advance 6, Clarity 10, Community 9.
**Weighted total:** 6.6

### Candidate 2 — Frankl's Union-Closed Set Conjecture (Extremal Set Theory / Combinatorics)
**Statement:** For every finite union-closed family 𝓕 of subsets of a finite set (𝓕 ≠ {∅}), there exists an element x contained in at least |𝓕|/2 members of 𝓕.
**Source:** Frankl (1979); Wikipedia; Open Problem Garden; Bruhn survey (2021, ~102 citations).
**Status:** OPEN. Verified open ("remains wide open," ~50 articles). 
**Known partial results:** True for families with ≤ 50 sets (computational); various weighted/relaxed versions. Gilmer (2022) proved a constant lower bound (some element in ≥ c·|𝓕| for small constant c), resolving a weakened version. Many incorrect claimed proofs circulate (arXiv/hal preprints).
**Attack routes:** (a) probabilistic method / weight functions (Gilmer's approach); (b) computational enumeration of "hard" families; (c) structural decomposition of union-closed families; (d) prove for a new natural class of families.
**Scores:** Significance 8, Originality 6, Attack route 6, Conceptual advance 5, Clarity 10, Community 9.
**Weighted total:** 7.05

### Candidate 3 — Seymour's Second Neighborhood Conjecture (Graph Theory / Digraphs)
**Statement:** Every finite oriented graph (simple digraph, no 2-cycles) has a vertex v such that |N⁺²(v)| ≥ |N⁺¹(v)|.
**Source:** Seymour (via Dean & Latka 1995); Doug West open problems.
**Status:** OPEN. Implies a special case of Caccetta–Häggkvist.
**Known partial results:** Proven for tournaments, some digraph classes, line digraphs, random graphs.
**Attack routes:** structural, averaging/double-counting, minimal counterexample.
**Scores:** Significance 7, Originality 6, Attack route 5, Conceptual advance 5, Clarity 9, Community 8.
**Weighted total:** 6.4

### Candidate 4 — Erdős Distinct Subset Sums Problem (Additive Combinatorics / Number Theory)
**Statement:** If A = {a₁<...<aₙ} has all 2ⁿ subset sums distinct, then max(A) ≥ c·2ⁿ (Erdős conjectured max(A) ≥ c·2ⁿ for some c>0; equivalently aₙ ≥ c·2ⁿ).
**Source:** Erdős ($500 prize); Open Problem Garden; recent arXiv work (2023 modular variant).
**Status:** OPEN. Best known: aₙ ≥ c·2ⁿ / √n (various authors); modular variant recently proved.
**Attack routes:** analytic number theory, circle method, Fourier analysis — requires advanced machinery.
**Scores:** Significance 8, Originality 5, Attack route 4, Conceptual advance 6, Clarity 9, Community 8.
**Weighted total:** 6.4

### Candidate 5 — Combinatorics on Words (e.g., Squarefree Extensions)
**Statement:** (Grytczuk conjecture) Every square-free word over a 4-letter alphabet can be extended by inserting one letter to remain square-free. Related: abelian square-free patterns.
**Source:** Grytczuk (2020, 2021); WORDS conference open problems (arXiv:1705.04055).
**Status:** OPEN.
**Attack routes:** computational word enumeration, morphism construction, pattern avoidance.
**Scores:** Significance 6, Originality 7, Attack route 7, Conceptual advance 5, Clarity 9, Community 6.
**Weighted total:** 6.55

## Comparison

| Candidate | Weighted Total |
|---|---:|
| Frankl's Union-Closed Set Conjecture | 7.05 |
| Combinatorics on Words | 6.55 |
| Erdős–Gyárfás Conjecture | 6.60 |
| Seymour's 2nd Neighborhood | 6.40 |
| Erdős Distinct Subset Sums | 6.40 |

## Selection Rationale

**Selected target: Frankl's Union-Closed Set Conjecture.**

Reasons:
1. **Highest weighted score (7.05)** across the transparent framework.
2. **Elementary, crystal-clear statement** — no advanced prerequisites to understand or verify (Clarity 10). This minimizes risk of quantifier/hypothesis errors.
3. **Computationally tractable** — I can enumerate union-closed families in Python, compute element frequencies, and search for structure/counterexamples. This matches my available tools (Python 3.14).
4. **Clear gap to bridge:** Gilmer (2022) proved a small constant lower bound; the full conjecture asks for 1/2. Even a new partial class or improved bound for a subclass is a genuine contribution.
5. **Active, recent literature** (Gilmer 2022; Bruhn survey 2021; ongoing preprints) — the problem is alive and the frontier is documented.
6. **Not a "legendary with no attack route" problem** — there are identifiable attack routes (weight functions, probabilistic method, structural decomposition, computation).

Risks acknowledged: heavily studied (~45 years), so novelty requires care; full resolution is unlikely — I will target a partial theorem (new class or improved bound) as a strong defensible result, while keeping the full conjecture as the aspirational goal.

Backup targets (in order): Erdős–Gyárfás, Combinatorics on Words.

## Next Step
Phase 3: Write the formal problem dossier for Frankl's Union-Closed Set Conjecture, then Phase 4: state-of-the-art reconstruction.
