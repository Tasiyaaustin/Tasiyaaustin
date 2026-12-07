"""Validate committed portfolio inputs and reproducible public examples.

Does not download licensed/course datasets or access production systems.
Run from any directory with numpy, pandas, scipy, scikit-learn installed.
"""
from pathlib import Path
import subprocess
import sys
import tempfile
import re
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor

ROOT = Path(__file__).resolve().parents[1]
def run(directory, *args):
    return subprocess.check_output([sys.executable, *args], cwd=ROOT / directory, text=True)

def check_links():
    for path in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
            if "://" in target or target.startswith(("#", "mailto:")):
                continue
            assert (path.parent / target.split("#")[0]).exists(), (path, target)
    for path in ROOT.rglob("*.svg"):
        ET.parse(path)
    print("Local Markdown targets and SVG XML: PASS")

def check_rail():
    directory = "03-process-automation/rail-container-visibility"
    print(run(directory, "-m", "unittest", "discover", "-s", "tests", "-v"))
    with tempfile.TemporaryDirectory() as temp:
        print(run(directory, "src/run_demo.py", "--as-of", "2026-10-19", "--output-dir", temp))
        for name in ("rail_action_view.csv", "update_need.csv"):
            actual = pd.read_csv(Path(temp) / name)
            expected = pd.read_csv(ROOT / directory / "output" / name)
            pd.testing.assert_frame_equal(actual, expected)
    print("Rail tests and committed outputs: PASS")

def check_forecasting():
    data = ROOT / "02-machine-learning/sku-demand-forecasting/data"
    weekly = pd.read_csv(data / "weekly_sku_orders.csv")
    panel = pd.read_csv(data / "modeling_panel.csv", parse_dates=["week"])
    pred = pd.read_csv(data / "holdout_predictions.csv", parse_dates=["week"])
    assert len(weekly) == 5200 and weekly.StockCode.nunique() == 100
    assert len(panel) == 4400 and len(pred) == 1300
    train = panel[panel.week < "2011-09-05"]
    test = panel[panel.week >= "2011-09-05"]
    assert len(train) == 3100 and len(test) == 1300
    features = ["lag1","lag2","lag3","lag4","lag8","roll4","roll8","week_index"]
    keys = ["StockCode","week"]
    pd.testing.assert_frame_equal(test[keys].reset_index(drop=True), pred[keys].reset_index(drop=True))
    np.testing.assert_allclose(test.orders, pred.orders)
    for name, model, target in [
        ("Ridge", Ridge(alpha=10), "Ridge_prediction"),
        ("Random Forest", RandomForestRegressor(n_estimators=200,min_samples_leaf=3,max_features=0.8,random_state=42,n_jobs=2), "RF_prediction"),
    ]:
        model.fit(train[features], train.orders)
        estimate = np.maximum(0, model.predict(test[features]))
        np.testing.assert_allclose(estimate, pred[target], rtol=1e-6, atol=1e-6)
        print(name, "retrained: PASS")
    for name, expected in [("lag1",25.01),("Ridge_prediction",22.38),("RF_prediction",23.01)]:
        wape = 100 * np.abs(pred.orders - pred[name]).sum() / pred.orders.sum()
        assert abs(wape - expected) < .0051, (name, wape)
        print(name, f"WAPE={wape:.2f}%")
    print("Raw workbook extraction: not covered (external data required)")

def check_optimization():
    lp = run("05-optimization/distribution-network-optimization", "optimize.py")
    assert "Profit: 10380.00" in lp and "Profit: 10910.00" in lp and "Profit uplift: 5.11%" in lp, lp
    mc = run("05-optimization/monte-carlo-investment-risk", "simulate.py")
    assert "Mean NPV: $751,699.58" in mc and "Negative NPV: 1.28%" in mc, mc
    print(lp, mc, sep="\n")
    print("Optimization and simulation: PASS (synthetic models only)")

if __name__ == "__main__":
    check_links()
    check_rail()
    check_forecasting()
    check_optimization()
