"""Unit tests & sanitization guards for Project #10 (IBM HR Attrition R + Python)."""

from __future__ import annotations

import pathlib
import pytest

from src.hr_attrition_engine import (
    HR_VERIFIED_STATS,
    HYPOTHESIS_TESTS_SUMMARY,
    compute_confidence_interval_and_z,
    compute_one_proportion_z_test,
    score_employee_attrition_risk,
    simulate_clt_sampling_means,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_verified_hr_summary_counts_and_rates() -> None:
    assert HR_VERIFIED_STATS["n_left"] + HR_VERIFIED_STATS["n_stayed"] == HR_VERIFIED_STATS["n_total"] == 1470
    assert HR_VERIFIED_STATS["attrition_rate_pct"] == pytest.approx(16.12, abs=0.01)
    assert HR_VERIFIED_STATS["cv_income"] == pytest.approx(0.724, abs=0.002)
    assert len(HYPOTHESIS_TESTS_SUMMARY) == 4


def test_hypothesis_tests_exact_calculations() -> None:
    prop = compute_one_proportion_z_test()
    assert prop["observed_prop_pct"] == 16.12
    assert prop["z_stat"] < -3.5
    assert prop["p_value"] < 0.001

    ci = compute_confidence_interval_and_z(h0_mean=6500.0)
    assert ci["ci_95_lower"] < 6500.0 < ci["ci_95_upper"]
    assert ci["p_value"] > 0.90


def test_clt_variance_shrinkage_from_n30_to_n100() -> None:
    c30 = simulate_clt_sampling_means(sample_size=30, n_trials=400, seed=123)
    c100 = simulate_clt_sampling_means(sample_size=100, n_trials=400, seed=123)
    assert c30["sd_of_means_usd"] > c100["sd_of_means_usd"]
    ratio = c30["sd_of_means_usd"] / c100["sd_of_means_usd"]
    assert 1.4 <= ratio <= 2.3


def test_attrition_risk_scorer_monotonicity() -> None:
    high = score_employee_attrition_risk(monthly_income_usd=2800.0, years_at_company=1, overtime=True, job_satisfaction=1)
    low = score_employee_attrition_risk(monthly_income_usd=12000.0, years_at_company=10, overtime=False, job_satisfaction=4)
    assert high["attrition_probability_pct"] > low["attrition_probability_pct"]
    assert high["risk_tier"] == "High Attrition Risk"
    assert low["risk_tier"] == "Low Risk"


def test_r_and_python_hygiene_and_zero_pii_or_raw_csvs() -> None:
    assert list(REPO_ROOT.rglob("*.csv")) == []
    r_code = (REPO_ROOT / "r_scripts" / "ibm_hr_attrition_analysis.R").read_text(encoding="utf-8")
    r_exec = "\n".join(l for l in r_code.splitlines() if not l.lstrip().startswith("#"))
    assert "setwd(" not in r_exec
    assert "family = binomial()" in r_exec

    py_code = (REPO_ROOT / "python" / "ibm_hr_attrition_ml.py").read_text(encoding="utf-8")
    for lib in ("pandas", "seaborn", "matplotlib", "LogisticRegression", "RandomForestClassifier"):
        assert lib in py_code

    for p in REPO_ROOT.rglob("*"):
        if p.is_file() and p.suffix in {".R", ".py", ".md"} and p.name != "test_hr_attrition.py":
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in ("1062241595", "C:\\Users\\", "Group 11"):
                assert tok not in txt, f"Forbidden token '{tok}' found in {p}"
