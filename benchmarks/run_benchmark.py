"""Бенчмарк"""


import sys
sys.path.insert(0, ".")

import csv
import time

from algo_package.sorts import insertion_sort, merge_sort
from algo_package.generators import (
    gen_random, gen_sorted, gen_reversed, gen_nearly_sorted, gen_many_duplicates,
)

SIZES = [100, 1000, 10000]
REPEATS = 5
SEED = 42

GENS = {
    "random": gen_random,
    "sorted": gen_sorted,
    "reversed": gen_reversed,
    "nearly_sorted": gen_nearly_sorted,
    "many_duplicates": gen_many_duplicates,
}

SORTS = {"insertion": insertion_sort, "merge": merge_sort}


def measure(fn, base):
    times = []
    for _ in range(REPEATS):
        copy = base[:]
        t0 = time.perf_counter()
        fn(copy)
        times.append(time.perf_counter() - t0)
    return min(times), sum(times) / len(times)


rows = []
for size in SIZES:
    for gen_name, gen_fn in GENS.items():
        base = gen_fn(size, seed=SEED)
        for sort_name, sort_fn in SORTS.items():
            if sort_name == "insertion" and size > 1000:
                continue
            best, avg = measure(sort_fn, base)
            rows.append({
                "size": size,
                "generator": gen_name,
                "sort": sort_name,
                "best_sec": round(best, 6),
                "avg_sec": round(avg, 6),
            })

with open("benchmarks/results.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

with open("benchmarks/results.md", "w") as f:
    f.write("# Бенчмарк\n\n")
    f.write(f"Повторов: {REPEATS}, seed: {SEED}\n\n")
    f.write("| размер | генератор | сортировка | лучший (с) | средний (с) |\n")
    f.write("|---:|---|---|---:|---:|\n")
    for r in rows:
        f.write(f"| {r['size']} | {r['generator']} | {r['sort']} | {r['best_sec']} | {r['avg_sec']} |\n")