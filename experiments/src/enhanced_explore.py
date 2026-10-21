"""
Enhanced computational exploration of union-closed families.

Goals:
  1. Better random generation of larger union-closed families.
  2. Local search (simulated annealing / hill climb) to minimize max_freq/|F|,
     searching for "hardest" families (testing whether any violate Frankl).
  3. Enumerate all union-closed families with all sets of size <= 2 (a tractable
     special case) for larger n, to test that case exhaustively.
  4. Collect statistics on hard families: size, universe, structure.
"""

from __future__ import annotations
from typing import List, Set, Tuple, Optional, Dict
import random
import json
import math

from explore_ucf import (
    all_subsets, is_union_closed, element_frequencies, max_frequency,
    frankl_holds, random_union_closed_family, mask_to_set, family_to_str,
)


def closure_under_union(seeds: List[int]) -> List[int]:
    """Smallest union-closed family containing all seeds."""
    closure = set(seeds)
    changed = True
    while changed:
        changed = False
        cur = list(closure)
        for a in cur:
            for b in cur:
                c = a | b
                if c not in closure:
                    closure.add(c)
                    changed = True
    return sorted(closure)


def random_large_family(n: int, num_sets_target: int, rng: random.Random,
                        include_empty: bool = True) -> List[int]:
    """Generate a random union-closed family by starting from random sets and
    closing under union, then optionally pruning."""
    seeds = [rng.randrange(1 << n) for _ in range(rng.randrange(1, 6))]
    if include_empty:
        seeds.append(0)
    fam = closure_under_union(seeds)
    # If too large, try smaller seed count; we just return what we get
    return fam


def hill_climb_minimize_ratio(n: int, steps: int, rng: random.Random,
                              include_empty: bool = True) -> Dict:
    """
    Hill-climb to find a union-closed family on [n] minimizing max_freq/|F|.
    State: a union-closed family. Move: add a random set and re-close, or
    remove a generator. We keep the family union-closed throughout.
    """
    # Start from a random family
    current = random_large_family(n, 0, rng, include_empty)
    if len(current) < 2:
        current = closure_under_union([0, rng.randrange(1, 1 << n)])
    _, _, cur_maxf, cur_m = frankl_holds(current, n)
    cur_ratio = cur_maxf / cur_m if cur_m > 0 else 1.0

    best = list(current)
    best_maxf, best_m, best_ratio = cur_maxf, cur_m, cur_ratio

    for step in range(steps):
        # Propose a move: add a random new set and close
        candidate_set = rng.randrange(1 << n)
        new_seeds = list(current) + [candidate_set]
        newfam = closure_under_union(new_seeds)
        if len(newfam) > (1 << n):  # can't exceed all subsets
            continue
        _, _, nmaxf, nm = frankl_holds(newfam, n)
        nratio = nmaxf / nm if nm > 0 else 1.0
        # accept if better (greedy), or sometimes accept worse (simulated annealing)
        temp = max(0.001, 0.1 * (1 - step / steps))
        if nratio < cur_ratio or rng.random() < math.exp((cur_ratio - nratio) / temp):
            current = newfam
            cur_ratio, cur_maxf, cur_m = nratio, nmaxf, nm
            if cur_ratio < best_ratio:
                best_ratio, best_maxf, best_m = cur_ratio, cur_maxf, cur_m
                best = list(current)

    holds, witness, maxf, m = frankl_holds(best, n)
    return {
        'n': n, 'steps': steps,
        'best_ratio': best_ratio, 'best_maxf': best_maxf, 'best_m': best_m,
        'frankl_holds': holds, 'witness': witness,
        'best_family': best,
    }


def enumerate_sets_size_at_most_2(n: int) -> List[List[int]]:
    """Enumerate ALL union-closed families on [n] where every set has size <= 2.
    Possible sets: empty(0), singletons {i}, pairs {i,j}.
    Brute force over all subsets of these, filtered by union-closure.
    Number of possible sets = 1 + n + C(n,2); feasible for n up to ~7-8."""
    possible = [0]  # empty set
    for i in range(n):
        possible.append(1 << i)  # singletons
    for i in range(n):
        for j in range(i + 1, n):
            possible.append((1 << i) | (1 << j))  # pairs

    families = []
    N = 1 << len(possible)
    for bits in range(N):
        fam = [possible[i] for i in range(len(possible)) if (bits >> i) & 1]
        if is_union_closed(fam):
            families.append(fam)
    return families


def explore_size_le_2(n: int) -> Dict:
    """Exhaustive exploration of union-closed families with all sets of size <= 2."""
    families = enumerate_sets_size_at_most_2(n)
    violations = 0
    min_ratio = float('inf')
    hardest = []
    count = 0
    nontrivial = 0  # m >= 3 and non-degenerate
    for fam in families:
        holds, witness, maxf, m = frankl_holds(fam, n)
        count += 1
        nondeg = not (m == 1 and fam == [0])
        if nondeg and m >= 3:
            nontrivial += 1
            ratio = maxf / m
            if not holds:
                violations += 1
            if ratio < min_ratio:
                min_ratio = ratio
                hardest = [(fam, maxf, m)]
            elif ratio == min_ratio:
                hardest.append((fam, maxf, m))
    return {
        'n': n,
        'num_families': count,
        'nontrivial': nontrivial,
        'violations': violations,
        'min_ratio': min_ratio,
        'num_hardest': len(hardest),
        'hardest': [(family_to_str(fam), maxf, m) for fam, maxf, m in hardest[:8]],
    }


def main():
    rng = random.Random(12345)

    print("=== Hill-climb search for hard families (n = 5..10) ===")
    hill_results = []
    for n in range(5, 11):
        res = hill_climb_minimize_ratio(n, steps=3000, rng=rng)
        hill_results.append(res)
        print(f"n={n}: best_ratio={res['best_ratio']:.4f} (maxf={res['best_maxf']}, |F|={res['best_m']}), "
              f"frankl_holds={res['frankl_holds']}")
        if res['best_family']:
            print(f"   family: {family_to_str(res['best_family'])}")

    print("\n=== Exhaustive: union-closed families with all sets of size <= 2 ===")
    size2_results = []
    for n in range(2, 9):
        res = explore_size_le_2(n)
        size2_results.append(res)
        print(f"n={n}: families={res['num_families']}, nontrivial={res['nontrivial']}, "
              f"violations={res['violations']}, min_ratio={res['min_ratio']:.4f}, "
              f"num_hardest={res['num_hardest']}")
        for h in res['hardest'][:3]:
            print(f"   hardest: {h[0]}  (maxf={h[1]}, |F|={h[2]})")

    # Save
    out = {'hill': hill_results, 'size_le_2': size2_results}
    # serialize families
    def ser(res):
        d = dict(res)
        d['best_family'] = [mask_to_set(m) for m in res.get('best_family', [])]
        d['hardest'] = [[h[0], h[1], h[2]] for h in res.get('hardest', [])]
        return d
    json_out = {'hill': [ser(r) for r in hill_results],
                'size_le_2': [{k: v for k, v in r.items() if k != 'hardest'} |
                              {'hardest': r['hardest']} for r in size2_results]}
    with open('results/enhanced_exploration.json', 'w') as f:
        json.dump(json_out, f, indent=2)
    print("\nSaved to results/enhanced_exploration.json")


if __name__ == '__main__':
    main()
