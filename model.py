"""StudyBudget: exact study-block allocation with diminishing returns."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import json

TOPICS = ("Calculus", "Chemistry", "Programming", "Linear algebra")
BASE_WEIGHTS = (5, 4, 3, 2)
CAPS = (6, 6, 6, 6)
MINIMUM = (1, 1, 1, 1)
BLOCK_MINUTES = 30

def value(allocation, weights):
    # Each successive block has half, one-third, etc. of the first block's value.
    return sum((Fraction(w, j) for n, w in zip(allocation, weights)
                for j in range(1, n + 1)), Fraction(0))

def feasible(budget):
    return (a for a in product(*(range(lo, hi + 1)
            for lo, hi in zip(MINIMUM, CAPS))) if sum(a) == budget)

def solve(budget, weights):
    if len(weights) != 4 or any(w <= 0 for w in weights):
        raise ValueError("Four positive weights required")
    choices = list(feasible(budget))
    if not choices:
        raise ValueError("Budget must be between 4 and 24 blocks")
    # Lexicographic tie breaking makes repeated runs identical.
    return max(choices, key=lambda a: (value(a, weights), a))

def balanced(budget):
    if not 4 <= budget <= 24:
        raise ValueError("Budget must be between 4 and 24 blocks")
    q, r = divmod(budget, 4)
    return tuple(q + (i < r) for i in range(4))

def record(budget, weights):
    best = solve(budget, weights)
    base = balanced(budget)
    return {"budget_blocks": budget, "weights": list(weights),
            "optimal_blocks": list(best), "baseline_blocks": list(base),
            "optimal_score": str(value(best, weights)),
            "baseline_score": str(value(base, weights)),
            "optimal_decimal": round(float(value(best, weights)), 4),
            "baseline_decimal": round(float(value(base, weights)), 4)}

def main():
    results = [record(12, BASE_WEIGHTS), record(8, BASE_WEIGHTS),
               record(16, BASE_WEIGHTS), record(12, (2, 4, 3, 5))]
    output = Path(__file__).with_name("results.json")
    output.write_text(json.dumps(results, indent=2) + "\n")
    for row in results:
        print(row)
    print("Wrote", output.name)

if __name__ == "__main__":
    main()
