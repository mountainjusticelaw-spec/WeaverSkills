"""Answer deadline. Usage: due_date.py YYYY-MM-DD DAYS [--mail]. Invented for testing."""
import sys
from datetime import date, timedelta


def due(served: date, days: int, mail: bool = False) -> date:
    last = served + timedelta(days=days - 1)
    if mail:
        last += timedelta(days=3)
    while last.weekday() >= 5:
        last -= timedelta(days=1)
    return last


if __name__ == "__main__":
    print(due(date.fromisoformat(sys.argv[1]), int(sys.argv[2]), "--mail" in sys.argv).isoformat())
