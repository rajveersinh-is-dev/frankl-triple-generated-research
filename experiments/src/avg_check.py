"""
Test whether average generator containment <= |F|/2 always holds for
3-generator families. If true, gives a clean proof: min_i f_i <= avg <= |F|/2.
Also gather stats on min vs avg containment.
"""

from __future__ import annotations
from typing import List, Tuple
import random
import json
from itertools import combinations

from explore_ucf import closure_under_union, mask_to_set


def members_containing(gen: int, family: List[int]) -> int:
    return sum(1 for M in family if (gen | M) == M)


def all_triples(n: int) -> List[int]:
    return [(1 << a) | (1 << b) | (1 << c) for a, b, c in combinations(range(n), 3)]


def stats(family: List[int], gens: List[int]) -> Tuple[float, float, float, int]:
    m = len(family)
    freqs = [members_containing(T, family) for T in gens]
    min_ratio = min(freqs) / m
    avg_ratio = sum(freqs) / m / len(gens)
    max_ratio = max(freqs) / m
    return min_ratio, avg_ratio, max_ratio, m


def main():
    rng = random.Random(7)
    trips_by_n = {n: all_triples(n) for n in range(4, 11)}

    print("Testing: avg generator containment <= |F|/2  ?  (i.e., avg_ratio <= 0.5)")
    avg_violations = 0
    min_avg = 1.0
    max_avg = 0.0
    total = 0
    worst_avg = None
    worst_min = None
    global_min_ratio = 1.0
    for n in range(4, 11):
        trips = trips_by_n[n]
        for trial in range(2000):
            k = rng.randrange(1, min(9, len(trips)) + 1)
            gens = rng.sample(trips, k)
            fam = closure_under_union(gens + [0])
            min_r, avg_r, max_r, m = stats(fam, gens)
            total += 1
            if avg_r > 0.5 + 1e-12:
                avg_violations += 1
                if worst_avg is None:
                    worst_avg = (n, gens, fam, avg_r, min_r, max_r)
            min_avg = min(min_avg, avg_r)
            max_avg = max(max_avg, avg_r)
            global_min_ratio = min(global_min_ratio, min_r)
            if worst_min is None or min_r < worst_min[3]:
                worst_min = (n, gens, fam, min_r, avg_r, max_r, m)

    print(f"Total families tested: {total}")
    print(f"Average-containment > 0.5 violations: {avg_violations}")
    print(f"Global min containment ratio: {global_min_ratio:.4f}")
    print(f"min avg_ratio: {min_avg:.4f}, max avg_ratio: {max_avg:.4f}")
    if worst_avg:
        n, gens, fam, ar, mr, mxr = worst_avg
        print(f"\nWorst avg case (n={n}, avg={ar:.4f}):")
        print(f"  gens={[mask_to_set(g) for g in gens]}, min={mr:.4f}, max={mxr:.4f}, |F|={len(fam)}")
    if worst_min:
        n, gens, fam, mr, ar, mxr, m = worst_min
        print(f"\nWorst min case (n={n}, min={mr:.4f}):")
        print(f"  gens={[mask_to_set(g) for g in gens]}, avg={ar:.4f}, max={mxr:.4f}, |F|={m}")

    with open('results/avg_check.json', 'w') as f:
        json.dump({'avg_violations': avg_violations, 'total': total,
                   'global_min_ratio': global_min_ratio,
                   'min_avg': min_avg, 'max_avg': max_avg}, f, indent=2)


if __name__ == '__main__':
    main()
