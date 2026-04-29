from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import pandas as pd


@dataclass
class DataProfile:
    rows: int
    columns: int
    numeric_columns: list[str]
    categorical_columns: list[str]
    datetime_columns: list[str]
    missing_values: dict[str, int]
    duplicate_rows: int
    sample_records: list[dict[str, Any]]


class DataProfilerAgent:
    """Builds a compact profile of an uploaded dataset."""

    def run(self, df: pd.DataFrame) -> DataProfile:
        working = df.copy()
        datetime_columns: list[str] = []

        for column in working.columns:
            if working[column].dtype == "object":
                parsed = pd.to_datetime(working[column], errors="coerce")
                if parsed.notna().mean() > 0.75:
                    working[column] = parsed
                    datetime_columns.append(column)

        numeric_columns = working.select_dtypes(include="number").columns.tolist()
        categorical_columns = working.select_dtypes(include=["object", "category", "bool"]).columns.tolist()

        return DataProfile(
            rows=len(working),
            columns=len(working.columns),
            numeric_columns=numeric_columns,
            categorical_columns=categorical_columns,
            datetime_columns=datetime_columns,
            missing_values=working.isna().sum().astype(int).to_dict(),
            duplicate_rows=int(working.duplicated().sum()),
            sample_records=working.head(5).astype(str).to_dict(orient="records"),
        )
