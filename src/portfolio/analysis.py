"""Small, deterministic exploratory analysis and classification baseline."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["tenure_months", "monthly_spend", "support_tickets"]
TARGET = "churned"


def load_data(path: str | Path) -> pd.DataFrame:
    """Read and validate the expected dataset schema."""
    data = pd.read_csv(path)
    required = set(FEATURES + [TARGET])
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    if data.empty or data[FEATURES + [TARGET]].isna().any().any():
        raise ValueError("Dataset must contain rows without missing required values")
    if not set(data[TARGET].unique()).issubset({0, 1}):
        raise ValueError("Target values must be binary 0/1")
    return data


def summarize(data: pd.DataFrame) -> dict[str, object]:
    """Return a concise EDA summary for the required columns."""
    return {
        "rows": int(len(data)),
        "columns": list(data.columns),
        "numeric_summary": data[FEATURES + [TARGET]].describe().round(2).to_dict(),
        "correlations": data[FEATURES + [TARGET]].corr().round(3).to_dict(),
    }


def fit_baseline(data: pd.DataFrame) -> tuple[object, float]:
    """Fit a held-out logistic-regression baseline with deterministic splitting."""
    x_train, x_test, y_train, y_test = train_test_split(
        data[FEATURES],
        data[TARGET],
        test_size=0.25,
        random_state=17,
        stratify=data[TARGET],
    )
    model = make_pipeline(
        ColumnTransformer([("scale", StandardScaler(), FEATURES)]),
        LogisticRegression(max_iter=500, random_state=17),
    )
    model.fit(x_train, y_train)
    return model, float(accuracy_score(y_test, model.predict(x_test)))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("data/customers.csv"))
    args = parser.parse_args()
    data = load_data(args.data)
    print(f"EDA: {summarize(data)}")
    _, score = fit_baseline(data)
    print(f"Illustrative held-out accuracy: {score:.3f}")


if __name__ == "__main__":
    main()
