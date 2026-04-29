from __future__ import annotations

from dataclasses import asdict
from typing import Any

import pandas as pd

from agents.anomaly_detector import AnomalyDetectorAgent
from agents.data_profiler import DataProfilerAgent
from agents.decision_advisor import DecisionAdvisorAgent
from agents.insight_generator import InsightGeneratorAgent
from agents.metric_analyzer import MetricAnalyzerAgent


class DataDecisionOrchestrator:
    """Coordinates all agents into a single end-to-end analysis pipeline."""

    def __init__(self) -> None:
        self.profiler = DataProfilerAgent()
        self.metric_analyzer = MetricAnalyzerAgent()
        self.anomaly_detector = AnomalyDetectorAgent()
        self.insight_generator = InsightGeneratorAgent()
        self.decision_advisor = DecisionAdvisorAgent()

    def run(self, df: pd.DataFrame) -> dict[str, Any]:
        profile = self.profiler.run(df)
        metrics = self.metric_analyzer.run(
            df=df,
            numeric_columns=profile.numeric_columns,
            categorical_columns=profile.categorical_columns,
            datetime_columns=profile.datetime_columns,
        )
        anomalies = self.anomaly_detector.run(df, profile.numeric_columns)
        insights = self.insight_generator.run(profile, metrics, anomalies)
        advice = self.decision_advisor.run(profile, metrics, anomalies, insights)

        return {
            "profile": asdict(profile),
            "metrics": asdict(metrics),
            "anomalies": asdict(anomalies),
            "insights": asdict(insights),
            "advice": asdict(advice),
        }
