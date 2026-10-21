"""
Computational exploration of union-closed families (Frankl's conjecture).

Frankl's Union-Closed Set Conjecture:
  Every finite union-closed family F (with F != {empty}) has an element x
  belonging to at least |F|/2 of the sets.

This module:
  - enumerates ALL union-closed families on [n] for small n (brute force)
  - computes max frequency ratio for each
  - verifies the conjecture on all enumerated families
  - finds "hardest" families (minimizing max_freq/|F|)
  - generates random union-closed families for larger n
"""

from __future__ import annotations
from itertools import combinations
from typing import List, Set, Tuple, FrozenSet, Dict, Optional
import random
import json
import sys

# Represent subsets of [n] as bitmasks (int). Element i (0-based) <-> bit i.
# Universe [n] = {0, 1, ..., n-1}. Full mask = (1<<n) - 1.
# Empty set = mask 0.


def all_subsets(n: int) -> List[int]:
    """All 2^n subsets of [n] as bitmasks, including empty set (mask 0)."""
    return list(range(1 << n))


def is_union_closed(family: List[int]) -> bool:
    """Check whether family (list of masks) is closed under pairwise union."""
    s = set(family)
    for a in family:
        for b in family:
            if (a | b) not in s:
                return False
    return True


def element_frequencies(family: List[int], n: int) -> List[int]:
    """freq[x] = number of sets in family containing element x, for x in [n]."""
    freq = [0] * n
    for mask in family:
        m = mask
        x = 0
        while m:
            if m & 1:
                freq[x] += 1
            m >>= 1
            x += 1
    return freq


def max_frequency(family: List[int], n: int) -> int:
    freq = element_frequencies(family, n)
    return max(freq) if freq else 0


def elements_in_family(family: List[int], n: int) -> List[int]:
    """Universe elements that appear in at least one set of family."""
    present = []
    for x in range(n):
        if any((mask >> x) & 1 for mask in family):
            present.append(x)
    return present


def frankl_holds(family: List[int], n: int) -> Tuple[bool, Optional[int], int, int]:
    """
    Return (holds, witness_element, max_freq, |F|).
    holds = True if some element has frequency >= |F|/2.
    """
    m = len(family)
    if m == 0 or n == 0:
        return True, None, 0, m
    freq = element_frequencies(family, n)
    maxf = max(freq)
    holds = maxf * 2 >= m  # maxf >= m/2  <=>  2*maxf >= m
    witness = freq.index(maxf) if holds else None
    return holds, witness, maxf, m


def enumerate_all_union_closed(n: int) -> List[List[int]]:
    """Brute-force enumerate all union-closed families on [n]. Feasible for n <= 4."""
    subs = all_subsets(n)
    families: List[List[int]] = []
    # iterate over all 2^(2^n) subfamilies
    N = 1 << len(subs)
    for bits in range(N):
        fam = [subs[i] for i in range(len(subs)) if (bits >> i) & 1]
        if is_union_closed(fam):
            families.append(fam)
    return families


def explore_small(n: int) -> Dict:
    """Explore all union-closed families on [n]; return summary stats."""
    families = enumerate_all_union_closed(n)
    results = []
    min_ratio = float('inf')
    hardest: List[Tuple[List[int], int, int]] = []  # (family, maxf, |F|)
    violations = 0
    count = 0
    nondegenerate = 0
    for fam in families:
        holds, witness, maxf, m = frankl_holds(fam, n)
        count += 1
        ratio = (maxf / m) if m > 0 else 0.0
        # non-degenerate: F != {empty}, i.e., not (m==1 and fam==[0])
        nondeg = not (m == 1 and fam == [0])
        # non-trivial: at least 3 sets (avoids tiny trivial 1/2 examples)
        nontrivial = nondeg and m >= 3
        if nontrivial:
            nondegenerate += 1
            if not holds:
                violations += 1
            if ratio < min_ratio:
                min_ratio = ratio
                hardest = [(fam, maxf, m)]
            elif ratio == min_ratio:
                hardest.append((fam, maxf, m))
        results.append({
            'family': fam,
            'n': n,
            'size': m,
            'maxf': maxf,
            'ratio': ratio,
            'frankl_holds': holds,
            'witness': witness,
            'nondegenerate': nondeg,
        })
    return {
        'n': n,
        'num_families': count,
        'nondegenerate': nondegenerate,
        'violations': violations,
        'min_ratio': min_ratio,
        'hardest': hardest[:10],  # cap
        'num_hardest': len(hardest),
    }


def random_union_closed_family(n: int, num_generators: int, include_empty: bool = True,
                                rng: Optional[random.Random] = None) -> List[int]:
    """Generate a random union-closed family: close random generators under union."""
    if rng is None:
        rng = random.Random()
    gens = [rng.randrange(1 << n) for _ in range(num_generators)]
    if include_empty:
        gens.append(0)
    # close under union
    closure = set(gens)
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


def random_explore(n: int, trials: int, seed: int = 0) -> Dict:
    rng = random.Random(seed)
    best_ratio = float('inf')
    best_fam = None
    best_maxf = 0
    best_m = 0
    holds_count = 0
    total = 0
    for _ in range(trials):
        num_gens = rng.randrange(1, 8)
        fam = random_union_closed_family(n, num_gens, include_empty=True, rng=rng)
        holds, witness, maxf, m = frankl_holds(fam, n)
        total += 1
        if holds:
            holds_count += 1
        ratio = maxf / m if m > 0 else 0.0
        nondeg = not (m == 1 and fam == [0])
        if nondeg and ratio < best_ratio:
            best_ratio = ratio
            best_fam = fam
            best_maxf = maxf
            best_m = m
    return {
        'n': n,
        'trials': total,
        'frankl_holds_count': holds_count,
        'best_ratio': best_ratio,
        'best_maxf': best_maxf,
        'best_m': best_m,
        'best_family': best_fam,
    }


def mask_to_set(mask: int) -> Tuple[int, ...]:
    return tuple(i for i in range(mask.bit_length() + 1) if (mask >> i) & 1)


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


def family_to_str(family: List[int]) -> str:
    return "{" + ", ".join("{" + ",".join(str(i) for i in mask_to_set(m)) or "0" + "}" for m in family) + "}"


def main():
    print("=== Frankl Union-Closed Set Conjecture: Computational Exploration ===\n")

    # Phase 1: brute force small n
    for n in range(0, 5):
        res = explore_small(n)
        print(f"--- Universe size n = {n} ---")
        print(f"  Total union-closed families: {res['num_families']}")
        print(f"  Non-degenerate (F != {{empty}}): {res['nondegenerate']}")
        print(f"  Frankl violations: {res['violations']} (expect 0 if conjecture true here)")
        print(f"  Min max-frequency ratio: {res['min_ratio']:.4f}")
        print(f"  Number of hardest families (at min ratio): {res['num_hardest']}")
        if res['hardest']:
            fam, maxf, m = res['hardest'][0]
            ratio_str = f"{maxf/m:.4f}" if m > 0 else "n/a (m=0)"
            print(f"  Example hardest family: size={m}, maxf={maxf}, ratio={ratio_str}")
            print(f"    {family_to_str(fam)}")
        print()

    # Phase 2: random exploration for larger n
    print("=== Random union-closed families (larger n) ===")
    for n in [5, 6, 7, 8]:
        res = random_explore(n, trials=2000, seed=42 + n)
        print(f"n={n}: trials={res['trials']}, frankl_holds={res['frankl_holds_count']}, "
              f"best_ratio={res['best_ratio']:.4f} (maxf={res['best_maxf']}, |F|={res['best_m']})")
        if res['best_family'] is not None:
            print(f"   best family: {family_to_str(res['best_family'])}")

    # Save results
    out = {
        'small': {str(n): explore_small(n) for n in range(0, 5)},
        'random': {str(n): random_explore(n, trials=2000, seed=42 + n) for n in [5, 6, 7, 8]},
    }
    # Convert families to sortable/list form for JSON
    def serialize(res):
        return {
            'n': res['n'], 'num_families': res['num_families'],
            'nondegenerate': res['nondegenerate'], 'violations': res['violations'],
            'min_ratio': res['min_ratio'], 'num_hardest': res['num_hardest'],
            'hardest': [[[mask_to_set(m) for m in fam], maxf, m] for fam, maxf, m in res['hardest']],
        }
    json_out = {
        'small': {k: serialize(v) for k, v in out['small'].items()},
        'random': out['random'],
    }
    with open('results/exploration.json', 'w') as f:
        json.dump(json_out, f, indent=2)
    print("\nSaved results to results/exploration.json")


if __name__ == '__main__':
    main()
