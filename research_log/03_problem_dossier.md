# Phase 3 — Problem Dossier: Frankl's Union-Closed Set Conjecture

**Target selected:** Frankl's Union-Closed Set Conjecture (also called the Union-Closed Sets Conjecture).
**Date:** 2026-10-21

---

## 1. Exact Conjecture (with all quantifiers)

**Conjecture (Frankl, 1979).** Let 𝓕 be a finite family of finite subsets of a finite universe U. Suppose:

1. (Union-closed) ∀ A, B ∈ 𝓕 : A ∪ B ∈ 𝓕.
2. (Non-degenerate) 𝓕 ≠ {∅} (equivalently, 𝓕 contains at least one non-empty set, or |𝓕| ≥ 2 with not just the empty set).

Then: ∃ x ∈ U such that |{ A ∈ 𝓕 : x ∈ A }| ≥ |𝓕| / 2.

I.e., some element of the universe belongs to at least half of the sets in the family.

**Equivalent common formulation:** In any finite union-closed set system with more than one set (and not just {∅}), some element appears in at least half the sets.

**Quantifiers made explicit:**
- ∀ finite universes U
- ∀ finite families 𝓕 ⊆ 𝒫(U)
- IF (𝓕 is union-closed) AND (𝓕 ≠ {∅})
- THEN ∃ x ∈ U : frequency(x) ≥ |𝓕|/2, where frequency(x) = |{A ∈ 𝓕 : x ∈ A}|.

**Note on the empty family:** If 𝓕 = ∅, the conclusion is vacuous (no element exists). The standard non-degeneracy excludes 𝓕 = {∅} (the family containing only the empty set), where every element has frequency 0 < 1/2 = |𝓕|/2. Actually for 𝓕 = {∅}, |𝓕| = 1, need element in ≥ 0.5 sets, i.e., ≥ 1 set, but ∅ has no elements, so no element appears. Hence the exclusion is necessary. Some formulations use "𝓕 contains a non-empty set" or "∪𝓕 ≠ ∅."

**We will adopt:** 𝓕 ≠ {∅} (i.e., the union of all sets in 𝓕 is non-empty, equivalently some set in 𝓕 is non-empty).

---

## 2. Definitions and Background

- **Family / set system:** A collection 𝓕 of sets.
- **Union-closed:** ∀ A, B ∈ 𝓕, A ∪ B ∈ 𝓕. (Closed under pairwise union; by induction, closed under finite union of any subcollection.)
- **Frequency / degree of an element x:** deg(x) = |{A ∈ 𝓕 : x ∈ A}|.
- **Max frequency:** Δ(𝓕) = max_{x ∈ ∪𝓕} deg(x).
- **Conjecture equivalently:** Δ(𝓕) ≥ |𝓕|/2 for every union-closed 𝓕 ≠ {∅}.
- **Abundant element:** an element with deg(x) ≥ |𝓕|/2.
- **Union-closed sets conjecture (UCS):** every union-closed 𝓕 ≠ {∅} has an abundant element.

**Simple observations:**
- If 𝓕 is union-closed and contains U (the full universe), then every x ∈ U has deg(x) = |𝓕| ≥ |𝓕|/2, trivial. The hard case is when no single set contains everything.
- The empty set ∅: if ∅ ∈ 𝓕, then ∅ ∪ A = A ∈ 𝓕, no new constraint. ∅ contributes 0 to every element's frequency, making the conjecture harder (dilutes frequencies). WLOG we can often assume ∅ ∉ 𝓕 or handle it.
- Duplicates: 𝓕 is a set of sets, no duplicates.

---

## 3. Best Verified Sources

1. **Wikipedia, "Union-closed sets conjecture"** — statement, status (open), known special cases, history. URL: https://en.wikipedia.org/wiki/Union-closed_sets_conjecture. Accessed 2026-10-21.
2. **H. Bruhn, "The journey of the union-closed sets conjecture," survey** — comprehensive survey, ~102 citations, ~50 articles. URL: https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.081/Henning/UCSurvey.pdf. Accessed 2026-10-21.
3. **Doug West, Open Problems — Graph Theory and Combinatorics, "Frankl's Union-Closed Set Conjecture"** — statement and partial results. URL: http://dwest.web.illinois.edu/openp/unionclos.html. Accessed 2026-10-21.
4. **J. Gilmer, "A constant lower bound for the union-closed sets conjecture" (2022)** — proved some element appears in ≥ c·|𝓕| for a positive constant c. Referenced via Gil Kalai blog (2022-11-17) and UnsolvedMath.
5. **Open Problem Garden, "Union-Closed Sets Conjecture"** — problem listing.
6. **UnsolvedMath, "Union-Closed Sets Conjecture (1979)"** — status and recent progress (2024 weakening to 0.01%).

Note: Several preprints claim proofs (arXiv, hal, alphaxiv) but none are established in the literature; the conjecture remains open. I will not rely on any claimed proof.

---

## 4. Current Known State of the Art

- **Status:** OPEN (as of 2026-10-21).
- **Computational verification:** True for all union-closed families with at most 50 sets (per Wikipedia / Bruhn survey). Larger verified bounds exist via SAT/ILP in some works.
- **Gilmer (2022):** Proved a CONSTANT lower bound — ∃ c > 0 such that in every union-closed 𝓕 ≠ {∅}, some element appears in ≥ c·|𝓕| sets. This resolves the "positive density" weakening but is far from 1/2. (Reported as ~small constant; some popular accounts mention ~0.01%, exact constant to verify from source.)
- **Special classes known true:** families with a smallest member of size 1 (trivial? need to verify), certain structured families.
- **Weighted versions:** Various weighted formulations studied (Reimer's inequality, etc.).
- **Equivalent formulations:** multiple (e.g., in terms of average set size, in terms of the "union-closed sets conjecture on the cube," etc.).

**Gap:** The conjecture asks for Δ(𝓕) ≥ |𝓕|/2 (frequency ≥ 50%). The best general result is a small constant c > 0 (Gilmer). Enormous gap remains between constant c and 1/2.

---

## 5. Strongest Known Partial Results

1. **Finite verification:** UCS holds for all union-closed families with |𝓕| ≤ 50 (computer search). Need to confirm exact bound from Bruhn survey.
2. **Gilmer's constant lower bound (2022):** Δ(𝓕) ≥ c·|𝓕| for an explicit small constant c > 0, for all union-closed 𝓕 ≠ {∅}. First positive-density result.
3. **Specific families:** UCS holds for various restricted classes (to be detailed from Bruhn survey): e.g., families where ∪𝓕 has small size, families with certain separation properties, etc.
4. **Weighted/Fractional versions:** Reimer's inequality and related results give bounds in a weighted setting.

---

## 6. Known Special Cases and Counterexamples

- **Counterexamples to STRONGENINGS:** There exist union-closed families where no element appears in > some fraction strictly less than 1/2 (showing 1/2 is tight as a universal bound — need an example where max frequency is exactly or near 1/2). The "tightness" of 1/2: consider 𝓕 = { {1}, {2}, {1,2} } — union-closed? {1}∪{2} = {1,2} ∈ 𝓕, {1}∪{1,2} = {1,2}, {2}∪{1,2} = {1,2}. Yes union-closed. |𝓕| = 3. Element 1 in 2 sets (2/3 ≥ 1/2 ✓), element 2 in 2 sets. OK abundant exists.
  
  To show 1/2 is tight: need a family where max frequency = exactly ⌈|𝓕|/2⌉ or approaches 1/2. Standard example: the family of all subsets of [n] of size ≥ something... Actually a classic tight example: 𝓕 = all subsets of [2] containing... Let me think of one where max frequency is close to 1/2.

  Consider 𝓕 = {∅, {1}, {2}, {1,2}} = 𝒫({1,2}). Union-closed. |𝓕| = 4. Element 1 in {1},{1,2} = 2 sets = 1/2. Element 2 in 2 sets = 1/2. So max frequency = 2 = |𝓕|/2 exactly. This shows 1/2 is tight (can't improve to >1/2 universally). Good.

- **No known counterexample to UCS itself** (that's the conjecture).

---

## 7. Three Potential Attack Strategies

### Strategy A — Weight Function / Probabilistic Method (Gilmer's lineage)
**Idea:** Assign weights to elements or sets and show some element has high weighted frequency, then convert to unweighted. Gilmer used a clever distribution over sets.
**Key lemma:** There exists a probability distribution μ on 𝓕 such that for the element x maximizing ∑_{A∋x} μ(A), we have ... ≥ c·|𝓕|.
**Assumptions:** Works for general union-closed families but gives only small c.
**What would follow:** Improved constant c; possibly c → 1/2 with a better distribution (this would prove the full conjecture).
**Risk:** The gap between small c and 1/2 is huge; may require a fundamentally different distribution.

### Strategy B — Structural Decomposition / Minimal Counterexample
**Idea:** Take a minimal counterexample 𝓕 (minimal |𝓕| or minimal |∪𝓕|) with no abundant element. Derive structural properties (e.g., every element has degree < |𝓕|/2; certain sets must exist; the family has a specific form) and derive a contradiction or show 𝓕 must be large.
**Key lemma:** In a minimal counterexample, every element has degree exactly in some narrow range, or the family decomposes as a product/union of smaller families.
**Assumptions:** Minimal counterexample exists (finite, by well-ordering on |𝓕|).
**What would follow:** Contradiction → proves UCS; or characterization of near-counterexamples.
**Risk:** Minimal counterexamples can be complex; deriving contradiction is hard.

### Strategy C — Computational + Inductive Classification
**Idea:** Use computation to enumerate all union-closed families up to some size, identify the "hard" ones (minimizing max frequency), detect a pattern/structure, then prove inductively that the pattern holds for all sizes.
**Key lemma:** A structural characterization of families with Δ(𝓕) < |𝓕|/2 (if any exist) — show they cannot exist, or characterize them.
**Assumptions:** The hard families have a recognizable structure extendable to larger sizes.
**What would follow:** Proof for all families (if structure is fully characterized) or for a large subclass.
**Risk:** Computation only covers finite cases; induction step may not hold.

---

## 8. What a Successful Result Would Add

- **Proof of full UCS:** Resolves a ~45-year-old open problem in extremal set theory (Erdős-valued, widely cited). Would be a major result.
- **Proof for a new natural class:** E.g., all union-closed families with |∪𝓕| ≤ k for fixed k, or all uniform families, or all families closed under both union and intersection. A genuine partial result.
- **Improved constant:** Raising Gilmer's constant c toward 1/2, even modestly, is a meaningful advance.
- **Structural characterization:** A new understanding of which elements must be abundant in union-closed families.

**Most defensible target for this project:** Prove UCS for a new, natural, non-trivial class of union-closed families, OR improve the general constant lower bound, OR prove UCS under an additional natural hypothesis (e.g., bounded universe size, or no set contains all others). I will aim for the strongest defensible result and be honest if only a partial theorem emerges.

---

## 9. Status of This Choice

This is an OPEN, consequential, elementary conjecture with a verified gap (constant c ≪ 1/2) and multiple attack routes. Computational exploration is feasible with Python. Selected as the primary target. Will revisit if a hard barrier emerges.
