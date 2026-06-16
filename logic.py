def get_next_difficulty(scores):

    if not scores:
        return "medium"

    if len(scores) < 3:
        return "medium"

    recent_scores = scores[-3:]

    if all(score >= 80 for score in recent_scores):
        return "hard"

    if all(score <= 40 for score in recent_scores):
        return "easy"

    return "medium"