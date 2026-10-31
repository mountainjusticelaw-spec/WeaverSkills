from stats import mean


def summary(scores):
    """Summarize a list of scores; None marks a missing score."""
    present = [s for s in scores if s is not None]
    return {"mean": round(mean(scores), 2), "count": len(present)}
