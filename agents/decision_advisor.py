from __future__ import annotations

from dataclasses import dataclass

from agents.anomaly_detector import AnomalyReport
from agents.data_profiler import DataProfile
from agents.insight_generator import InsightReport
from agents.metric_analyzer import MetricAnalysis


@dataclass
class DecisionAdvice:
    recommendations: list[str]


class DecisionAdvisorAgent:
    """Produces prioritized, action-oriented recommendations."""

    def run(
        self,
        profile: DataProfile,
        metrics: MetricAnalysis,
        anomalies: AnomalyReport,
        insights: InsightReport,
    ) -> DecisionAdvice:
        recommendations: list[str] = []

        if sum(profile.missing_values.values()) > 0:
            recommendations.append("建立数据质量看板，对缺失率最高的字段设置采集校验规则，减少后续分析偏差。")

        if anomalies.anomalies and sum(len(v) for v in anomalies.anomalies.values()) > 0:
            recommendations.append("对异常记录进行分层复核：先区分真实业务波峰与数据录入错误，再决定是否修正或单独建模。")

        if metrics.top_categories:
            recommendations.append("围绕高频类别制定精细化策略，例如优先投放资源、优化库存或调整运营节奏。")

        if metrics.time_series:
            recommendations.append("将核心指标接入定时监控，设置环比/同比阈值告警，帮助管理层提前识别趋势变化。")

        recommendations.append("将该 Agent 接入日报或周报流程，自动生成经营分析摘要，减少人工取数和报告撰写时间。")

        return DecisionAdvice(recommendations=recommendations)
