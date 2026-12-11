"""Regenerate the illustrative synthetic dataset using a fixed seed."""

import csv
import random
from pathlib import Path


def generate(path: Path, rows: int = 120, seed: int = 23) -> None:
    random.seed(seed)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["tenure_months", "monthly_spend", "support_tickets", "churned"])
        for _ in range(rows):
            tenure = random.randint(1, 60)
            spend = round(random.uniform(25, 80), 2)
            tickets = random.randint(0, 6)
            label = int(tenure < 15 and tickets >= 3)
            writer.writerow([tenure, spend, tickets, label])


if __name__ == "__main__":
    generate(Path("data/customers.csv"))
