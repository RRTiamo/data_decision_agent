from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd


@dataclass
class AnomalyReport:
    anomalies: dict[str, list[dict[str, Any]]]


class AnomalyDetectorAgent:
    """Detects simple numeric anomalies using robust IQR thresholds."""

    def run(self, df: pd.DataFrame, numeric_columns: list[str]) -> AnomalyReport:
        result: dict[str, list[dict[str, Any]]] = {}
        for col in numeric_columns:
            series = pd.to_numeric(df[col], errors="coerce")
            clean = series.dropna()
            if len(clean) < 8:
                continue

            q1 = clean.quantile(0.25)
            q3 = clean.quantile(0.75)
            iqr = q3 - q1
            if iqr == 0 or np.isnan(iqr):
                continue

            low = q1 - 1.5 * iqr
            high = q3 + 1.5 * iqr
            mask = (series < low) | (series > high)
            anomalies = df.loc[mask].copy()
            if anomalies.empty:
                result[col] = []
                continue

            result[col] = [
                {
                    "row_index": int(idx),
                    "value": float(series.loc[idx]),
                    "reason": f"outside IQR range [{low:.2f}, {high:.2f}]",
                }
                for idx in anomalies.index[:20]
            ]
        return AnomalyReport(anomalies=result)
