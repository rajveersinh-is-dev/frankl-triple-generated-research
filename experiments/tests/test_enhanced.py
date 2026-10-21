import sys
sys.path.insert(0, 'experiments/src')
from enhanced_explore import hill_climb_minimize_ratio, explore_size_le_2
from explore_ucf import mask_to_set
import random

rng = random.Random(12345)
print('=== Hill climb n=5..8 ===')
for n in range(5, 9):
    res = hill_climb_minimize_ratio(n, steps=800, rng=rng)
    print(f'n={n}: ratio={res["best_ratio"]:.4f} maxf={res["best_maxf"]} |F|={res["best_m"]} holds={res["frankl_holds"]}')
    print(f"   {[mask_to_set(m) for m in res['best_family']]}")

print()
print('=== Exhaustive sets<=2 n=2..6 ===')
for n in range(2, 7):
    res = explore_size_le_2(n)
    print(f'n={n}: families={res["num_families"]} nontriv={res["nontrivial"]} viol={res["violations"]} minratio={res["min_ratio"]:.4f} hardest={res["num_hardest"]}')
    for h in res['hardest'][:3]:
        print(f'   hardest: {h[0]} (maxf={h[1]}, |F|={h[2]})')
