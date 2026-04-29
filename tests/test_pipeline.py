from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agents.orchestrator import DataDecisionOrchestrator


def test_pipeline_runs_on_sample_data():
    df = pd.read_csv(ROOT / "sample_data" / "sales_sample.csv")
    report = DataDecisionOrchestrator().run(df)
    assert report["profile"]["rows"] == 20
    assert report["insights"]["insights"]
    assert report["advice"]["recommendations"]
