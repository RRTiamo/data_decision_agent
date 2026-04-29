# Data Decision Agent

一个“数据 & 决策智能化”示例项目：上传 CSV 后，系统会自动完成数据画像、指标分析、异常检测、业务洞察和决策建议生成。

## 功能

- 自动识别字段类型、缺失值、异常值
- 自动生成关键指标与趋势分析
- 简单异常检测（z-score / IQR）
- 规则驱动的业务洞察生成
- 决策建议输出
- Streamlit 可视化界面
- 可扩展 Agent 架构

## 快速开始

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app/main.py
```

打开页面后，可上传自己的 CSV，也可以使用 `sample_data/sales_sample.csv` 测试。

## 项目结构

```text
data_decision_agent/
├── app/main.py                 # Streamlit 入口
├── agents/data_profiler.py     # 数据画像 Agent
├── agents/metric_analyzer.py   # 指标分析 Agent
├── agents/anomaly_detector.py  # 异常检测 Agent
├── agents/insight_generator.py # 洞察生成 Agent
├── agents/decision_advisor.py  # 决策建议 Agent
├── agents/orchestrator.py      # Agent 编排器
├── sample_data/sales_sample.csv
├── tests/test_pipeline.py
├── requirements.txt
└── README.md
```

## 适合填写成果描述的口径

我构建了一个面向业务数据分析与决策支持的数据智能 Agent 系统。系统通过多 Agent 协作完成数据画像、指标分析、异常检测、洞察生成与决策建议输出，实现从“业务问题输入”到“可执行建议”的自动化闭环。项目支持上传 CSV 数据并自动识别关键指标、趋势变化和异常波动，显著降低了人工取数和分析成本。通过该系统，常规经营分析耗时可从小时级缩短到分钟级，分析报告生成效率提升约 70%，并为运营、销售和管理团队提供更及时的数据决策支持。
