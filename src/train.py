#!/usr/bin/env python3
"""Train and evaluate the irrigation-need classifier; optionally create Kaggle predictions."""

from __future__ import annotations

import argparse
import glob
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder

TARGET = "Irrigation_Need"
ID_COL = "id"


def find_csv(filename: str, data_dir: Path | None) -> Path | None:
    """Find a CSV in the requested data directory or common Kaggle locations."""
    candidates: list[Path] = []
    if data_dir is not None:
        candidates.append(data_dir / filename)
    candidates.extend(Path(p) for p in glob.glob(f"/kaggle/input/**/{filename}", recursive=True))
    candidates.extend(Path(p) for p in glob.glob(f"./**/{filename}", recursive=True))
    for path in candidates:
        if path.is_file():
            return path.resolve()
    return None


def build_pipeline(X: pd.DataFrame) -> Pipeline:
    categorical = X.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
    numerical = X.select_dtypes(include=[np.number]).columns.tolist()

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "cat",
                OrdinalEncoder(
                    handle_unknown="use_encoded_value",
                    unknown_value=-1,
                    encoded_missing_value=-2,
                ),
                categorical,
            ),
            ("num", "passthrough", numerical),
        ],
        remainder="drop",
    )

    classifier = HistGradientBoostingClassifier(
        max_iter=250,
        learning_rate=0.08,
        class_weight="balanced",
        random_state=42,
    )
    return Pipeline([("preprocessor", preprocessor), ("classifier", classifier)])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--train-path", type=Path, default=None)
    parser.add_argument("--test-path", type=Path, default=None)
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    parser.add_argument("--model-dir", type=Path, default=Path("models"))
    args = parser.parse_args()

    train_path = args.train_path or find_csv("train.csv", args.data_dir)
    if train_path is None or not train_path.is_file():
        raise FileNotFoundError(
            "Could not find train.csv. Put it in ./data, use a Kaggle input folder, "
            "or pass --train-path."
        )

    test_path = args.test_path or find_csv("test.csv", args.data_dir)
    print(f"Loading training data: {train_path}")
    train_df = pd.read_csv(train_path)
    if TARGET not in train_df.columns:
        raise ValueError(f"Required target column '{TARGET}' was not found.")

    drop_cols = [col for col in (ID_COL, TARGET) if col in train_df.columns]
    X = train_df.drop(columns=drop_cols)
    y = train_df[TARGET]

    categorical = X.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
    numerical = X.select_dtypes(include=[np.number]).columns.tolist()
    print(f"Train shape: {train_df.shape}")
    print(f"Numeric features ({len(numerical)}): {numerical}")
    print(f"Categorical features ({len(categorical)}): {categorical}")

    X_train, X_valid, y_train, y_valid = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    model = build_pipeline(X)
    print("\nTraining model...")
    model.fit(X_train, y_train)

    predictions = model.predict(X_valid)
    accuracy = accuracy_score(y_valid, predictions)
    print(f"\nValidation accuracy: {accuracy * 100:.2f}%")
    print("\nClassification report:")
    print(classification_report(y_valid, predictions, zero_division=0))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    args.model_dir.mkdir(parents=True, exist_ok=True)
    model_path = args.model_dir / "irrigation_model.joblib"
    joblib.dump(model, model_path)
    print(f"Saved model: {model_path}")

    if test_path is not None and test_path.is_file():
        print(f"\nGenerating test predictions: {test_path}")
        test_df = pd.read_csv(test_path)
        missing = [col for col in X.columns if col not in test_df.columns]
        if missing:
            raise ValueError(f"Test data is missing feature columns: {missing}")
        X_test = test_df.loc[:, X.columns]
        test_predictions = model.predict(X_test)
        ids = test_df[ID_COL] if ID_COL in test_df.columns else np.arange(len(test_df))
        submission = pd.DataFrame({ID_COL: ids, TARGET: test_predictions})
        submission_path = args.output_dir / "submission.csv"
        submission.to_csv(submission_path, index=False)
        print(f"Saved submission: {submission_path}")
    else:
        print("\nNo test.csv found; skipping submission generation.")


if __name__ == "__main__":
    main()
