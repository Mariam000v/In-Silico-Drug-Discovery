"""Portfolio addition: summarize the five reported scores per group (kcal/mol)."""
import csv
from decimal import Decimal
from pathlib import Path
from statistics import median


def summarize(path):
    with path.open(newline="", encoding="utf-8") as source:
        rows = csv.DictReader(source)
        for row in rows:
            scores = [Decimal(row[f"rank_{i}"]) for i in range(1, 6)]
            if scores != sorted(scores):
                raise ValueError(f"Check rank order for {row['target']}")
            yield row["target"], min(scores), median(scores), max(scores), max(scores) - min(scores)


if __name__ == "__main__":
    print("Target", "Min", "Median", "Max", "Span", sep="\t")
    for result in summarize(Path(__file__).with_name("scores.csv")):
        print(*result, sep="\t")
