"""
Test: In triple-generated union-closed families, is EVERY element abundant
(deg(x) >= |F|/2)? If so, Frankl holds trivially for this class.

Also test the converse direction of my earlier argument:
  - If a non-abundant element exists -> generator version holds (f_i <= deg(x)).
  - So generator version can only fail if ALL elements abundant.
"""

from __future__ import annotations
from typing import List, Tuple
import random
from itertools import combinations

from explore_ucf import closure_under_union, mask_to_set, element_frequencies


def all_triples(n: int) -> List[int]:
    return [(1 << a) | (1 << b) | (1 << c) for a, b, c in combinations(range(n), 3)]


def stats(family: List[int], n: int) -> Tuple[float, float, int]:
    """Return (min_freq_ratio, max_freq_ratio, |F|). freq = deg(x)/|F| over appearing elements."""
    m = len(family)
    if m == 0:
        return 1.0, 0.0, 0
    freq = element_frequencies(family, n)
    # appearing elements only
    appearing = [f for x, f in enumerate(freq) if f > 0]
    if not appearing:
        return 1.0, 0.0, m
    return min(appearing) / m, max(appearing) / m, m


def main():
    rng = random.Random(2026)
    print("=== Triple-generated families: is every element abundant (deg >= |F|/2)? ===\n")
    print(f"{'n':>4} {'trials':>7} {'min_minRatio':>14} {'min_ever_below_half':>18}")
    global_min = 1.0
    ever_below = False
    example = None
    for n in [5, 6, 7, 8]:
        trips = all_triples(n)
        for _ in range(3000):
            k = rng.randrange(1, min(8, len(trips)) + 1)
            gens = rng.sample(trips, k)
            fam = closure_under_union(gens + [0])
            min_r, max_r, m = stats(fam, n)
            global_min = min(global_min, min_r)
            if min_r < 0.5 - 1e-12:
                ever_below = True
                example = (n, gens, fam, min_r, max_r, m)
        print(f"n={n}: tracked so far -> global_min={global_min:.4f}, ever_below_half={ever_below}")
    print(f"\nGlobal min element frequency ratio: {global_min:.4f}")
    print(f"Any element below half: {ever_below}")
    if example:
        n, gens, fam, min_r, max_r, m = example
        print(f"Example below half: n={n}, min_ratio={min_r:.4f}, max_ratio={max_r:.4f}, |F|={m}")
        print(f"  gens={[mask_to_set(g) for g in gens]}")
        print(f"  family={[mask_to_set(M) for M in fam]}")


if __name__ == '__main__':
    main()
