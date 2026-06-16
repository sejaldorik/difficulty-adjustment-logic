from logic import get_next_difficulty

test_cases = [
    [90, 80, 100],   # High scores
    [20, 30, 40],    # Low scores
    [70, 60, 75],    # Medium scores
    [90],            # Less than 3 scores
    []               # Empty list
]

for scores in test_cases:

    result = get_next_difficulty(scores)

    print(
        f"Scores: {scores} -> Difficulty: {result}"
    )