"""
Test the intermediate claim:

Claim: Any intersection-closed family F ⊆ 2^[k] containing ∅, [k], and all
singletons {i} has average set size <= k/2.

This is relevant because:
- For a triple-generated union-closed family, the members biject with closed
  sets S ⊆ [k] under cl(S) = {i : T_i ⊆ union_{j in S} T_j}.
- These closed sets form an intersection-closed family containing ∅, [k], and
  all singletons (no triple is a proper subset of another triple).
- avg generator-containment <= 1/2  <=>  avg closed-set size <= k/2.
- If proven, this gives Frankl's generator version for 3-generators, hence
  Frankl's conjecture for triple-generated union-closed families.

We generate intersection-closed families containing ∅,[k],singletons by closing
random set collections under intersection, and check whether avg <= k/2 always.
Also search for the maximum avg (trying to find a counterexample).
"""

from __future__ import annotations
from typing import List, Set, Tuple
import random
from itertools import combinations


def all_subsets_masks(k: int) -> List[int]:
    return list(range(1 << k))


def close_under_intersection(seeds: List[int], k: int) -> List[int]:
    """Smallest intersection-closed family containing seeds."""
    closure = set(seeds)
    changed = True
    while changed:
        changed = False
        cur = list(closure)
        for a in cur:
            for b in cur:
                c = a & b
                if c not in closure:
                    closure.add(c)
                    changed = True
    return sorted(closure)


def intersection_closed_family_from_basis(basis: List[int], k: int) -> List[int]:
    """Build intersection-closed family: close basis under intersection, ensure
    contains 0 (empty), (1<<k)-1 (full), and all singletons."""
    seeds = list(basis) + [0, (1 << k) - 1]
    for i in range(k):
        seeds.append(1 << i)
    return close_under_intersection(seeds, k)


def avg_set_size(family: List[int], k: int) -> float:
    if not family:
        return 0.0
    return sum(bin(m).count('1') for m in family) / len(family)


def random_search_max_avg(k: int, trials: int, rng: random.Random) -> Dict:
    """Randomly build intersection-closed families containing ∅,[k],singletons,
    track max average set size."""
    allsets = all_subsets_masks(k)
    full = (1 << k) - 1
    best_avg = -1.0
    best_fam = None
    count = 0
    over_half = 0
    for _ in range(trials):
        # pick random subset of "medium/large" sets as basis
        num_basis = rng.randrange(1, 8)
        basis = rng.sample([m for m in allsets if 1 <= bin(m).count('1') <= k - 1],
                           min(num_basis, len([m for m in allsets if 1 <= bin(m).count('1') <= k - 1])))
        fam = intersection_closed_family_from_basis(basis, k)
        count += 1
        av = avg_set_size(fam, k)
        if av > best_avg:
            best_avg = av
            best_fam = fam
        if av > k / 2 + 1e-12:
            over_half += 1
    return {
        'k': k, 'trials': count, 'best_avg': best_avg,
        'k_over_2': k / 2, 'over_half': over_half,
        'best_family_size': len(best_fam) if best_fam else 0,
    }


def main():
    rng = random.Random(2026)
    print("=== Intersection-closed + singletons: avg set size <= k/2? ===\n")
    print(f"{'k':>3} {'trials':>7} {'best_avg':>9} {'k/2':>6} {'over_half':>10}")
    any_over = 0
    for k in range(2, 8):
        res = random_search_max_avg(k, trials=5000, rng=rng)
        any_over += res['over_half']
        print(f"{k:>3} {res['trials']:>7} {res['best_avg']:>9.4f} {res['k_over_2']:>6.1f} {res['over_half']:>10}")
    print(f"\nAny family with avg > k/2: {any_over} (expect 0 if claim true)")

    # Also test the exhaustive case for small k: all intersection-closed families
    # containing ∅,[k],singletons. For k=4 there are 2^(2^4 - ...) too many.
    # Instead, note: the family of ALL subsets has avg = k/2 exactly (tight).
    print("\nTight example: F = all 2^[k] subsets -> avg = k/2 exactly.")


if __name__ == '__main__':
    main()
