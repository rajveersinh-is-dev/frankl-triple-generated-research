"""
Test average generator containment <= 1/2 on STRUCTURED 3-generator families
designed to maximize containment (highly overlapping triples, complete hypergraphs,
sunflowers). If avg <= 0.5 holds even here, the claim is robust.
"""

from __future__ import annotations
from typing import List, Tuple
from itertools import combinations
from explore_ucf import closure_under_union, mask_to_set


def members_containing(gen: int, family: List[int]) -> int:
    return sum(1 for M in family if (gen | M) == M)


def stats(family: List[int], gens: List[int]) -> Tuple[float, int]:
    m = len(family)
    freqs = [members_containing(T, family) for T in gens]
    return min(freqs) / m, sum(freqs) / m / len(gens), max(freqs) / m, m


def all_triples(n: int) -> List[int]:
    return [(1 << a) | (1 << b) | (1 << c) for a, b, c in combinations(range(n), 3)]


def main():
    print("=== Structured 3-generator families: avg containment <= 0.5? ===\n")
    any_violation = False

    # 1. Complete 3-uniform hypergraph on [m]: all triples from [m]
    print("--- Complete 3-uniform hypergraph on [m] ---")
    for m in range(4, 9):
        gens = all_triples(m)
        fam = closure_under_union(gens + [0])
        min_r, avg_r, max_r, sz = stats(fam, gens)
        ok = avg_r <= 0.5 + 1e-12
        if not ok:
            any_violation = True
        print(f"  m={m}: k={len(gens)} triples, |F|={sz}, min={min_r:.4f}, avg={avg_r:.4f}, max={max_r:.4f}, avg<=0.5: {ok}")

    # 2. Sunflower: triples {0, i, i+1} all share element 0
    print("\n--- Sunflower triples {0, i, i+1} ---")
    for n in range(5, 11):
        gens = [(1 << 0) | (1 << i) | (1 << ((i + 1) % n)) for i in range(1, n)]
        gens = list(dict.fromkeys(gens))  # dedup
        fam = closure_under_union(gens + [0])
        min_r, avg_r, max_r, sz = stats(fam, gens)
        ok = avg_r <= 0.5 + 1e-12
        if not ok:
            any_violation = True
        print(f"  n={n}: k={len(gens)}, |F|={sz}, min={min_r:.4f}, avg={avg_r:.4f}, max={max_r:.4f}, avg<=0.5: {ok}")

    # 3. Star-like: triples {0, 1, i} for various i (share edge {0,1})
    print("\n--- Star triples {0, 1, i} ---")
    for n in range(4, 11):
        gens = [(1 << 0) | (1 << 1) | (1 << i) for i in range(2, n)]
        fam = closure_under_union(gens + [0])
        min_r, avg_r, max_r, sz = stats(fam, gens)
        ok = avg_r <= 0.5 + 1e-12
        if not ok:
            any_violation = True
        print(f"  n={n}: k={len(gens)}, |F|={sz}, min={min_r:.4f}, avg={avg_r:.4f}, max={max_r:.4f}, avg<=0.5: {ok}")

    # 4. All triples containing a fixed pair {0,1}
    print("\n--- All triples containing fixed pair {0,1} ---")
    for n in range(4, 10):
        gens = [(1 << 0) | (1 << 1) | (1 << i) for i in range(2, n)]
        fam = closure_under_union(gens + [0])
        min_r, avg_r, max_r, sz = stats(fam, gens)
        ok = avg_r <= 0.5 + 1e-12
        if not ok:
            any_violation = True
        print(f"  n={n}: k={len(gens)}, |F|={sz}, min={min_r:.4f}, avg={avg_r:.4f}, max={max_r:.4f}, avg<=0.5: {ok}")

    print(f"\nAny violation of avg <= 0.5: {any_violation}")


if __name__ == '__main__':
    main()
