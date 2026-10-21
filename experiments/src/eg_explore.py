"""
Erdős–Gyárfás Conjecture: computational exploration.

Conjecture: Every finite simple graph with minimum degree >= 3 contains a simple
cycle whose length is a power of 2 (4, 8, 16, 32, ...).

OPEN for bipartite cubic graphs.

This module:
  - generates random bipartite cubic graphs (configuration model on bipartition)
  - enumerates all simple cycle lengths (DFS, feasible for small graphs)
  - checks whether a power-of-2 cycle exists
  - finds "hardest" graphs (maximizing the smallest power-of-2 cycle length)
  - verifies the conjecture on all generated graphs
"""

from __future__ import annotations
from typing import List, Set, Tuple, Optional, Dict
import random
import json
from collections import defaultdict, deque


def random_bipartite_cubic(n_each: int, rng: random.Random,
                           max_tries: int = 50) -> Optional[Tuple[List[Set[int]], int]]:
    """
    Generate a random simple bipartite cubic graph with bipartition (L, R),
    each of size n_each. Every vertex has degree 3.
    Uses the configuration model: each side has 3*n_each stubs, pair them up,
    reject if self-loops (impossible in bipartite) or multi-edges.
    Returns (adjacency list as list of sets, total vertices) or None on failure.
    """
    N = 2 * n_each
    L = list(range(n_each))
    R = list(range(n_each, N))
    for _ in range(max_tries):
        adj: List[Set[int]] = [set() for _ in range(N)]
        # stubs on left and right
        Lstubs = [v for v in L for _ in range(3)]
        Rstubs = [v for v in R for _ in range(3)]
        rng.shuffle(Lstubs)
        rng.shuffle(Rstubs)
        ok = True
        for i in range(len(Lstubs)):
            u = Lstubs[i]
            v = Rstubs[i]
            if v in adj[u]:
                ok = False
                break
            adj[u].add(v)
            adj[v].add(u)
        if not ok:
            continue
        # verify all degrees exactly 3
        if all(len(adj[v]) == 3 for v in range(N)):
            return adj, N
    return None


def cycle_lengths(adj: List[Set[int]], max_len: Optional[int] = None) -> Set[int]:
    """
    Enumerate lengths of all simple cycles in an undirected graph via DFS.
    Returns set of cycle lengths. Caps at max_len if given.
    """
    n = len(adj)
    lengths: Set[int] = set()
    if max_len is None:
        max_len = n

    # For each start vertex s, DFS paths starting at s; when we reach a neighbor
    # of the current vertex that is s and path length >= 3, record a cycle.
    # To avoid duplicates, only consider cycles where s is the smallest vertex.
    for s in range(n):
        stack: List[Tuple[int, List[int], Set[int]]] = [(s, [s], {s})]
        while stack:
            v, path, seen = stack.pop()
            if len(path) > max_len:
                continue
            for w in adj[v]:
                if w == s and len(path) >= 3:
                    lengths.add(len(path))
                elif w > s and w not in seen and len(path) < max_len:
                    stack.append((w, path + [w], seen | {w}))
    return lengths


def has_power_of_two_cycle(adj: List[Set[int]]) -> Tuple[bool, Optional[int], Set[int]]:
    """Return (has_pow2, smallest_pow2_length, all_power_of_two_lengths)."""
    lens = cycle_lengths(adj)
    pow2 = {l for l in lens if l > 0 and (l & (l - 1)) == 0}
    if pow2:
        return True, min(pow2), pow2
    return False, None, set()


def min_power_of_two_cycle(adj: List[Set[int]]) -> Optional[int]:
    _, m, _ = has_power_of_two_cycle(adj)
    return m


def main():
    rng = random.Random(2026)
    print("=== Erdos-Gyarfas: bipartite cubic graphs ===\n")
    print(f"{'n_each':>7} {'trials':>7} {'all_have_pow2':>14} {'min_pow2_max':>13} {'hard_example'}")
    worst = None  # (n_each, adj, min_pow2)
    for n_each in [4, 5, 6, 7, 8]:
        trials = 0
        all_have = 0
        max_min_pow2 = 0
        worst_adj = None
        for _ in range(2000):
            res = random_bipartite_cubic(n_each, rng)
            if res is None:
                continue
            adj, N = res
            trials += 1
            has, m, pow2 = has_power_of_two_cycle(adj)
            if has:
                all_have += 1
                if m > max_min_pow2:
                    max_min_pow2 = m
                    worst_adj = adj
        if worst_adj is not None and (worst is None or max_min_pow2 > worst[2]):
            worst = (n_each, worst_adj, max_min_pow2)
        print(f"{n_each:>7} {trials:>7} {all_have}/{trials:<6}        {max_min_pow2:>13} "
              f"{'min pow2 cycle = ' + str(max_min_pow2) if max_min_pow2 else 'none'}")

    if worst:
        n_each, adj, mp2 = worst
        print(f"\nWorst example: n_each={n_each}, N={2*n_each}, smallest power-of-2 cycle = {mp2}")
        # print adjacency
        for v in range(len(adj)):
            print(f"  {v}: {sorted(adj[v])}")

    # Save results
    out = {'note': 'EG bipartite cubic random exploration'}
    with open('results/eg_exploration.json', 'w') as f:
        json.dump(out, f, indent=2)
    print("\nSaved.")


if __name__ == '__main__':
    main()
