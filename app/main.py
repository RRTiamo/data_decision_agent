from __future__ import annotations

import json
from pathlib import Path
import sys

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agents.orchestrator import DataDecisionOrchestrator


st.set_page_config(page_title="Data Decision Agent", page_icon="📊", layout="wide")
st.title("📊 Data Decision Agent")
st.caption("上传 CSV，自动完成数据画像、指标分析、异常检测、业务洞察和决策建议。")

uploaded_file = st.file_uploader("上传 CSV 文件", type=["csv"])
use_sample = st.checkbox("使用示例销售数据", value=uploaded_file is None)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
elif use_sample:
    df = pd.read_csv(ROOT / "sample_data" / "sales_sample.csv")
else:
    st.info("请上传 CSV 文件或选择示例数据。")
    st.stop()

st.subheader("数据预览")
st.dataframe(df.head(50), use_container_width=True)

if st.button("运行智能分析", type="primary"):
    orchestrator = DataDecisionOrchestrator()
    report = orchestrator.run(df)

    profile = report["profile"]
    metrics = report["metrics"]
    anomalies = report["anomalies"]
    insights = report["insights"]
    advice = report["advice"]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("行数", profile["rows"])
    col2.metric("列数", profile["columns"])
    col3.metric("数值字段", len(profile["numeric_columns"]))
    col4.metric("重复行", profile["duplicate_rows"])

    st.subheader("关键指标")
    if metrics["numeric_summary"]:
        st.dataframe(pd.DataFrame(metrics["numeric_summary"]).T, use_container_width=True)
    else:
        st.warning("没有识别到数值字段。")

    st.subheader("趋势图")
    ts = metrics.get("time_series") or {}
    if ts:
        trend_df = pd.DataFrame(ts["records"])
        trend_df[ts["date_column"]] = pd.to_datetime(trend_df[ts["date_column"]])
        fig = px.line(trend_df, x=ts["date_column"], y=ts["metric_column"], markers=True)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("未识别到可用于趋势分析的日期字段和数值字段。")

    st.subheader("业务洞察")
    for item in insights["insights"]:
        st.success(item)

    st.subheader("决策建议")
    for idx, item in enumerate(advice["recommendations"], start=1):
        st.write(f"{idx}. {item}")

    st.subheader("异常检测")
    if any(anomalies["anomalies"].values()):
        st.json(anomalies["anomalies"])
    else:
        st.info("未发现显著异常。")

    st.download_button(
        label="下载完整分析 JSON",
        data=json.dumps(report, ensure_ascii=False, indent=2, default=str),
        file_name="data_decision_agent_report.json",
        mime="application/json",
    )
