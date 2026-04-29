from __future__ import annotations

from dataclasses import dataclass

from agents.anomaly_detector import AnomalyReport
from agents.data_profiler import DataProfile
from agents.metric_analyzer import MetricAnalysis


@dataclass
class InsightReport:
    insights: list[str]


class InsightGeneratorAgent:
    """Turns raw analysis output into business-readable insights."""

    def run(
        self,
        profile: DataProfile,
        metrics: MetricAnalysis,
        anomalies: AnomalyReport,
    ) -> InsightReport:
        insights: list[str] = []

        insights.append(
            f"数据集包含 {profile.rows} 行、{profile.columns} 列，其中数值字段 {len(profile.numeric_columns)} 个，类别字段 {len(profile.categorical_columns)} 个。"
        )

        missing_total = sum(profile.missing_values.values())
        if missing_total > 0:
            worst = max(profile.missing_values, key=profile.missing_values.get)
            insights.append(f"存在 {missing_total} 个缺失值，缺失最多的字段是 {worst}，建议优先治理该字段的数据质量。")
        else:
            insights.append("未发现明显缺失值，数据完整性较好。")

        for col, summary in list(metrics.numeric_summary.items())[:3]:
            insights.append(
                f"核心指标 {col} 的总量为 {summary['sum']}，均值为 {summary['mean']}，最大值为 {summary['max']}。"
            )

        for col, items in list(metrics.top_categories.items())[:2]:
            if items:
                top = items[0]
                insights.append(f"类别字段 {col} 中，占比最高的是 {top['value']}，出现 {top['count']} 次。")

        anomaly_count = sum(len(v) for v in anomalies.anomalies.values())
        if anomaly_count:
            insights.append(f"检测到 {anomaly_count} 条潜在异常记录，建议结合业务上下文确认是否为活动峰值、录入错误或系统异常。")
        else:
            insights.append("未检测到显著数值异常，指标分布相对稳定。")

        return InsightReport(insights=insights)
