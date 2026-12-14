# Lab 04 Exercise 2: Judges' Final Score

def calculate_final_score(scores):
    if len(scores) < 3:
        return 0

    scores = scores.copy()
    scores.remove(max(scores))
    scores.remove(min(scores))

    return sum(scores) / len(scores)
