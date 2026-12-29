"""Pure-Python Statistical Engine for IBM HR Employee Attrition (N = 1,470).

Encodes the exact verified summary statistics from `R_Group_FAT1.R` (currency
standardized to USD `$`), exact one-proportion Z-test, 95% confidence interval,
Central Limit Theorem (CLT) simulation, and an interactive People Analytics
attrition-risk scorer for Streamlit.
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List

HR_VERIFIED_STATS: Dict[str, Any] = {
    "n_total": 1470,
    "n_left": 237,
    "n_stayed": 1233,
    "attrition_rate_pct": round(237 / 1470 * 100.0, 2),  # 16.12%
    "leavers_below_median_income": 160,
    "leavers_below_median_pct": round(160 / 237 * 100.0, 2),  # 67.51%
    "mean_income_usd": 6502.93,
    "median_income_usd": 4919.00,
    "sd_income_usd": 4707.96,
    "cv_income": round(4707.96 / 6502.93, 3),  # 0.724
    "stayed_mean_income_usd": 6832.74,
    "left_mean_income_usd": 4787.09,
    "income_gap_usd": round(6832.74 - 4787.09, 2),  # $2,045.65
}

HYPOTHESIS_TESTS_SUMMARY: List[Dict[str, str]] = [
    {
        "test": "Welch Two-Sample t-test (Income ~ Attrition)",
        "null_hypothesis": "H0: Mean monthly income of leavers = stayers",
        "result": "Stayers $6,833 vs. Leavers $4,787 (gap $2,046, p < 0.001)",
        "decision": "Reject H0 — lower compensation strongly associates with attrition",
    },
    {
        "test": "One-Proportion Test (Attrition Rate vs. 20%)",
        "null_hypothesis": "H0: Organization attrition rate = 20.0%",
        "result": "Observed 16.12% (237 / 1,470), z = -3.72, p = 0.0002",
        "decision": "Reject H0 — attrition is significantly below the 20% benchmark",
    },
    {
        "test": "Z-Test for Mean Income vs. $6,500",
        "null_hypothesis": "H0: Population mean monthly income = $6,500",
        "result": "Sample mean $6,502.93, 95% CI [$6,262, $6,744], p = 0.981",
        "decision": "Fail to reject H0 — mean is statistically indistinguishable from $6,500",
    },
    {
        "test": "Central Limit Theorem (1,000 Resamples)",
        "null_hypothesis": "Sampling mean distribution approaches Normal as n rises",
        "result": "SD shrinks by ~1.83x from n = 30 to n = 100 despite right-skewed income",
        "decision": "Verified empirically — justifies normal-theory CIs on large HR cohorts",
    },
]


def _normal_two_tailed_p(z: float) -> float:
    return math.erfc(abs(z) / math.sqrt(2.0))


# Compute 95% CI [$6,262, $6,744] and Z-test; p = 0.981 indicates sample mean ($6,503) is statistically indistinguishable from $6,500.
def compute_confidence_interval_and_z(
    mean_usd: float = HR_VERIFIED_STATS["mean_income_usd"],
    sd_usd: float = HR_VERIFIED_STATS["sd_income_usd"],
    n: int = HR_VERIFIED_STATS["n_total"],
    h0_mean: float = 6500.0,
) -> Dict[str, float]:
    """Compute exact 95% confidence interval and two-tailed Z-test vs. h0_mean."""
    if n <= 1 or sd_usd <= 0:
        raise ValueError("n must be > 1 and sd_usd must be > 0.")
    se = sd_usd / math.sqrt(n)
    z_crit = 1.959963984540054
    z_stat = (mean_usd - h0_mean) / se
    return {
        "standard_error": round(se, 2),
        "ci_95_lower": round(mean_usd - z_crit * se, 2),
        "ci_95_upper": round(mean_usd + z_crit * se, 2),
        "z_stat": round(z_stat, 4),
        "p_value": round(_normal_two_tailed_p(z_stat), 4),
    }


# Run one-proportion Z-test vs. 20% target; z = -3.72 (p = 0.0002) confirms attrition is significantly below benchmark.
def compute_one_proportion_z_test(
    k_success: int = HR_VERIFIED_STATS["n_left"],
    n_total: int = HR_VERIFIED_STATS["n_total"],
    p0: float = 0.20,
) -> Dict[str, float]:
    """Compute exact one-proportion Z-test against benchmark rate p0."""
    if not 0 < p0 < 1 or n_total <= 0 or not 0 <= k_success <= n_total:
        raise ValueError("Invalid inputs for one-proportion test.")
    p_hat = k_success / n_total
    se0 = math.sqrt(p0 * (1.0 - p0) / n_total)
    z_stat = (p_hat - p0) / se0
    return {
        "observed_prop_pct": round(p_hat * 100.0, 2),
        "benchmark_prop_pct": round(p0 * 100.0, 2),
        "z_stat": round(z_stat, 4),
        "p_value": round(_normal_two_tailed_p(z_stat), 6),
    }


# Simulate CLT sample means; empirical SD closely matching sigma/sqrt(n) validates normal-theory confidence intervals.
def simulate_clt_sampling_means(
    sample_size: int = 30,
    n_trials: int = 1000,
    seed: int = 123,
) -> Dict[str, Any]:
    """Simulate CLT sampling distribution of sample means from a right-skewed lognormal income distribution."""
    if not 5 <= sample_size <= 500 or not 50 <= n_trials <= 5000:
        raise ValueError("sample_size must be in [5, 500] and n_trials in [50, 5000].")
    rng = random.Random(seed)
    # Calibrate lognormal parameters to IBM HR mean=$6,502.93, sd=$4,707.96
    mu_raw = HR_VERIFIED_STATS["mean_income_usd"]
    sd_raw = HR_VERIFIED_STATS["sd_income_usd"]
    sigma_sq = math.log(1.0 + (sd_raw / mu_raw) ** 2)
    sigma = math.sqrt(sigma_sq)
    mu = math.log(mu_raw) - 0.5 * sigma_sq

    means: List[float] = []
    for _ in range(n_trials):
        s = sum(math.exp(rng.gauss(mu, sigma)) for _ in range(sample_size)) / sample_size
        means.append(round(s, 2))

    avg_m = sum(means) / len(means)
    sd_m = math.sqrt(sum((x - avg_m) ** 2 for x in means) / (len(means) - 1))
    return {
        "sample_size": sample_size,
        "n_trials": n_trials,
        "mean_of_means_usd": round(avg_m, 2),
        "sd_of_means_usd": round(sd_m, 2),
        "theoretical_se_usd": round(sd_raw / math.sqrt(sample_size), 2),
        "sample_means": means,
    }


# Score individual attrition probability; higher risk tiers flag low-pay, short-tenure, overtime-heavy profiles for HR intervention.
def score_employee_attrition_risk(
    monthly_income_usd: float,
    years_at_company: int,
    overtime: bool,
    job_satisfaction: int,
) -> Dict[str, Any]:
    """Illustrative calibrated logistic attrition scorer reflecting verified IBM HR drivers."""
    if not 1000.0 <= monthly_income_usd <= 25000.0:
        raise ValueError("monthly_income_usd must be within [1000, 25000].")
    if not 0 <= years_at_company <= 40:
        raise ValueError("years_at_company must be within [0, 40].")
    if not 1 <= job_satisfaction <= 4:
        raise ValueError("job_satisfaction must be an integer 1..4.")

    logit = (
        -0.55
        - 0.00018 * (monthly_income_usd - 5000.0)
        - 0.095 * years_at_company
        + (1.25 if overtime else -0.35)
        - 0.38 * (job_satisfaction - 2.5)
    )
    prob = 1.0 / (1.0 + math.exp(-logit))
    tier = "High Attrition Risk" if prob >= 0.45 else ("Moderate Risk" if prob >= 0.20 else "Low Risk")
    return {
        "attrition_probability_pct": round(prob * 100.0, 2),
        "risk_tier": tier,
    }


if __name__ == "__main__":
    print("95% CI & Z-Test:", compute_confidence_interval_and_z())
    print("One-Proportion Test (vs 20%):", compute_one_proportion_z_test())
    c30 = simulate_clt_sampling_means(30, 500)
    c100 = simulate_clt_sampling_means(100, 500)
    print(f"CLT SD ratio (n=30 vs n=100): {c30['sd_of_means_usd'] / c100['sd_of_means_usd']:.2f}")
