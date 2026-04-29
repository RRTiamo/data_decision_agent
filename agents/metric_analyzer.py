from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import pandas as pd


@dataclass
class MetricAnalysis:
    numeric_summary: dict[str, dict[str, float]]
    top_categories: dict[str, list[dict[str, Any]]]
    time_series: dict[str, Any]


class MetricAnalyzerAgent:
    """Analyzes key metrics, category distributions, and optional time trends."""

    def run(
        self,
        df: pd.DataFrame,
        numeric_columns: list[str],
        categorical_columns: list[str],
        datetime_columns: list[str],
    ) -> MetricAnalysis:
        numeric_summary: dict[str, dict[str, float]] = {}
        for col in numeric_columns:
            series = pd.to_numeric(df[col], errors="coerce").dropna()
            if series.empty:
                continue
            numeric_summary[col] = {
                "sum": round(float(series.sum()), 2),
                "mean": round(float(series.mean()), 2),
                "median": round(float(series.median()), 2),
                "min": round(float(series.min()), 2),
                "max": round(float(series.max()), 2),
                "std": round(float(series.std(ddof=0)), 2),
            }

        top_categories: dict[str, list[dict[str, Any]]] = {}
        for col in categorical_columns[:5]:
            counts = df[col].astype(str).value_counts(dropna=False).head(5)
            top_categories[col] = [
                {"value": str(idx), "count": int(val)} for idx, val in counts.items()
            ]

        time_series: dict[str, Any] = {}
        if datetime_columns and numeric_columns:
            date_col = datetime_columns[0]
            metric_col = numeric_columns[0]
            temp = df[[date_col, metric_col]].copy()
            temp[date_col] = pd.to_datetime(temp[date_col], errors="coerce")
            temp[metric_col] = pd.to_numeric(temp[metric_col], errors="coerce")
            temp = temp.dropna()
            if not temp.empty:
                grouped = temp.set_index(date_col).resample("D")[metric_col].sum().reset_index()
                time_series = {
                    "date_column": date_col,
                    "metric_column": metric_col,
                    "records": grouped.tail(60).to_dict(orient="records"),
                }

        return MetricAnalysis(
            numeric_summary=numeric_summary,
            top_categories=top_categories,
            time_series=time_series,
        )
