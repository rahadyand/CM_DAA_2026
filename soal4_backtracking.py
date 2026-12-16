"""CM DAA Soal 4: reproduksi instansi 5 paket, S1, W=28.

Gunakan --source-dir dan --dataset apabila direktori proyek berbeda.
Solver Greedy dan DP asli diimpor tanpa perubahan.
"""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

PROJECT = Path(r'D:\Kuliah\SEMESTER 3\Desain & Analisis Algoritma\Artikel\Source_Code_DAA_Final')
HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_source = HERE / 'team_source' if (HERE / 'team_source').is_dir() else PROJECT / 'Source_Code'
    default_dataset = HERE / 'Dataset' / 'dataset_10.csv'
    if not default_dataset.is_file():
        default_dataset = PROJECT / 'Dataset' / 'dataset_10.csv'
    parser.add_argument('--source-dir', type=Path, default=default_source)
    parser.add_argument('--dataset', type=Path, default=default_dataset)
    args = parser.parse_args()
    sys.path.insert(0, str(args.source_dir.resolve()))
    from metrics import Item, Solution, verify_solution
    import greedy
    from dynamic_programming import solve_dp

    paths = [args.source_dir / f for f in ('greedy.py', 'dynamic_programming.py')]
    before = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    with args.dataset.open(encoding='utf-8-sig', newline='') as file:
        rows = sorted(csv.DictReader(file), key=lambda row: row['package_id'])
    items = tuple(Item(r['package_id'], int(r['weight_kg']), int(r['priority_score'])) for r in rows[:5])
    assert len(items) == 5 and all(r['scenario_id'] == 'S1' for r in rows[:5])
    capacity = 28
    visited = pruned = feasible = 0
    best = Solution((), 0, 0, capacity)
    chosen = []

    def dfs(i, weight, score):
        nonlocal visited, pruned, feasible, best
        visited += 1
        if weight > capacity:
            pruned += 1
            return
        if i == len(items):
            feasible += 1
            if score > best.total_priority_score:
                best = Solution(tuple(chosen), weight, score, capacity - weight)
            return
        item = items[i]
        chosen.append(item.package_id)
        dfs(i + 1, weight + item.weight_kg, score + item.priority_score)
        chosen.pop()
        dfs(i + 1, weight, score)

    dfs(0, 0, 0)
    comparisons = 0
    original_compare = greedy.compare_ratio

    def counted_compare(a, b):
        nonlocal comparisons
        comparisons += 1
        return original_compare(a, b)

    greedy.compare_ratio = counted_compare
    try:
        g = greedy.solve_greedy(items, capacity)
    finally:
        greedy.compare_ratio = original_compare
    dp = solve_dp(items, capacity)
    print('Python', sys.version.split()[0])
    for name, solution in [('Backtracking', best), ('Greedy', g), ('DP', dp)]:
        verify_solution(items, capacity, solution)
        print(f'{name}: {", ".join(solution.selected_ids)} | weight={solution.total_weight_kg} kg | score={solution.total_priority_score} | remaining={solution.remaining_capacity_kg} kg')
    n = len(items)
    take = sum(max(0, capacity - item.weight_kg + 1) for item in items)
    print(f'Backtracking: visited={visited}, pruned={pruned}, feasible_leaves={feasible}')
    print(f'Greedy: ratio_comparisons={comparisons}, capacity_checks={n}, selected={len(g.selected_ids)}')
    print(f'DP: table_cells={(n+1)*(capacity+1)}, base_cells={n+capacity+1}, updated_cells={n*capacity}')
    print(f'DP: skip={n*capacity}, take={take}, alternatives={n*capacity+take}, reconstruction_steps={n}')
    assert (visited, pruned, feasible) == (51, 8, 18)
    assert best.total_priority_score == dp.total_priority_score == 860
    assert all(hashlib.sha256(p.read_bytes()).hexdigest() == h for p, h in before.items())
    print('PASS: hasil layak, Backtracking cocok dengan penelusuran, DP optimum sama, berkas asli tidak berubah.')


if __name__ == '__main__':
    main()
