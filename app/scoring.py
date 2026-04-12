def calculate_score(issues: list[str]) -> float:
    """
    Start from 100 and deduct 20 points per issue.
    The minimum score is 0.
    """
    score = 100 - (len(issues) * 20)
    return float(max(0, score))
