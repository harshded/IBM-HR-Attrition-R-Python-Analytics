"""Interactive People Analytics Workbench: IBM HR Attrition (R + Python)."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.hr_attrition_engine import (
    HR_VERIFIED_STATS,
    HYPOTHESIS_TESTS_SUMMARY,
    compute_confidence_interval_and_z,
    compute_one_proportion_z_test,
    score_employee_attrition_risk,
    simulate_clt_sampling_means,
)

st.set_page_config(
    page_title="IBM HR Attrition | People Analytics (R + Python)",
    page_icon="👥",
    layout="wide",
    initial_sidebar_state="expanded",
)

NAVY = "#1D4ED8"
TEAL = "#0D9488"
RED = "#DC2626"

with st.sidebar:
    st.title("👥 People Analytics")
    st.caption("IBM HR Attrition (N = 1,470) — Dual R + Python Suite")
    st.divider()
    st.markdown(
        """
        **Code Implementations:**
        - **R:** `r_scripts/ibm_hr_attrition_analysis.R` (`dplyr`, `ggplot2`, `t.test`, `prop.test`, `aov`, `glm`)
        - **Python:** `python/ibm_hr_attrition_ml.py` (`pandas`, `scipy`, `seaborn`, `matplotlib`, `scikit-learn`)
        """
    )
    st.info("Currency standardized to USD ($) matching the official Kaggle IBM HR dataset.")
    st.caption("Role: Group Leader / Lead People Analytics Analyst")

st.title("IBM HR Employee Attrition: Statistical Inference & ML Workbench (R + Python)")
st.caption("Hypothesis Testing, 95% Confidence Intervals, Central Limit Theorem & Logistic/RF Attrition Risk Modeling")

k1, k2, k3, k4 = st.columns(4)
k1.metric(
    "Workforce Cohort",
    f"{HR_VERIFIED_STATS['n_total']:,}",
    f"{HR_VERIFIED_STATS['n_left']} Leavers ({HR_VERIFIED_STATS['attrition_rate_pct']}%)",
    help="Total IBM HR employees analyzed; 16.12% left voluntarily vs. 83.88% retained.",
)
k2.metric(
    "Mean Monthly Income",
    f"${HR_VERIFIED_STATS['mean_income_usd']:,.2f}",
    f"Median ${HR_VERIFIED_STATS['median_income_usd']:,.0f} (CV {HR_VERIFIED_STATS['cv_income']})",
    help="Average monthly salary is higher than the median because senior roles pull the distribution right.",
)
k3.metric(
    "Stayer vs. Leaver Pay Gap",
    f"${HR_VERIFIED_STATS['income_gap_usd']:,.0f}/mo",
    "$6,833 vs. $4,787 (p < .001)",
    help="Statistically significant monthly income gap between retained employees and those who left.",
)
k4.metric(
    "Leavers Below Median Pay",
    f"{HR_VERIFIED_STATS['leavers_below_median_income']} / 237",
    f"{HR_VERIFIED_STATS['leavers_below_median_pct']}% of all attrition",
    help="Share of all departing employees earning below the $4,919 company median monthly income.",
)

with st.expander("Quick Guide: How to Use This App & Key Concepts Explained", expanded=False):
    st.markdown(
        """
        **How to navigate this workbench:**
        - **Tab 1 (Overview & Pay Gap):** Review verified attrition counts, USD pay benchmarks, and all 4 hypothesis tests.
        - **Tab 2 (Hypothesis Lab):** Move sliders to test observed attrition and average pay against your own management targets.
        - **Tab 3 (CLT Simulator):** Adjust sample size (`n`) to see how sample averages converge to a clean bell curve.
        - **Tab 4 (Risk Scorer):** Test how pay, tenure, overtime, and job satisfaction shift an employee's estimated flight risk.

        **Key concepts in plain English:**
        - **Welch t-Test & Z-Test:** Check whether observed pay or attrition differences are statistically real or just random noise.
        - **Central Limit Theorem (CLT):** Shows that averages of large samples follow a predictable normal curve even when salaries are skewed.
        - **Logistic Regression:** Produces realistic attrition probabilities bounded strictly between `0%` and `100%`.
        """
    )

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1. Executive Overview & Pay Gap",
        "2. Hypothesis Testing Lab",
        "3. Central Limit Theorem (CLT)",
        "4. Employee Attrition Risk Scorer",
    ]
)

# --- TAB 1 ---
with tab1:
    st.caption(
        "What this view shows: Compares retained vs. departing employees and highlights the $2,046/month compensation gap confirmed by hypothesis testing."
    )
    c1, c2 = st.columns(2)
    with c1:
        fig_att = go.Figure(
            go.Bar(
                x=["Retained (No)", "Left (Yes)"],
                y=[HR_VERIFIED_STATS["n_stayed"], HR_VERIFIED_STATS["n_left"]],
                marker_color=[TEAL, RED],
                text=[f"1,233 (83.9%)", f"237 (16.1%)"],
                textposition="outside",
            )
        )
        fig_att.update_layout(title="IBM HR Attrition Breakdown (N = 1,470)", yaxis_title="Employees", height=360, plot_bgcolor="white")
        st.plotly_chart(fig_att, use_container_width=True)

    with c2:
        fig_pay = go.Figure(
            go.Bar(
                x=["Overall Mean", "Stayers Mean", "Leavers Mean", "Overall Median"],
                y=[
                    HR_VERIFIED_STATS["mean_income_usd"],
                    HR_VERIFIED_STATS["stayed_mean_income_usd"],
                    HR_VERIFIED_STATS["left_mean_income_usd"],
                    HR_VERIFIED_STATS["median_income_usd"],
                ],
                marker_color=[NAVY, TEAL, RED, "#64748B"],
                text=["$6,503", "$6,833", "$4,787", "$4,919"],
                textposition="outside",
            )
        )
        fig_pay.update_layout(title="Monthly Income Benchmarks (USD)", yaxis_title="USD / Month", height=360, plot_bgcolor="white")
        st.plotly_chart(fig_pay, use_container_width=True)

    st.subheader("Verified Statistical Hypothesis Tests Summary")
    st.dataframe(pd.DataFrame(HYPOTHESIS_TESTS_SUMMARY), use_container_width=True, hide_index=True)

# --- TAB 2 ---
with tab2:
    st.subheader("Interactive Hypothesis Testing Calculator (One-Proportion & Mean Z-Test)")
    st.caption(
        "What this view shows: Test whether the company's 16.12% attrition rate or $6,503 mean salary differs significantly from any benchmark target you choose (α = 0.05)."
    )
    hc1, hc2 = st.columns(2)
    with hc1:
        st.markdown("#### Test 1: Attrition Rate vs. Target Benchmark ($H_0: p = p_0$)")
        p0_pct = st.slider("Benchmark Attrition Rate (%)", 10.0, 30.0, 20.0, step=0.5)
        prop_res = compute_one_proportion_z_test(p0=p0_pct / 100.0)
        st.metric(
            "Observed vs. Benchmark",
            f"{prop_res['observed_prop_pct']}% vs. {prop_res['benchmark_prop_pct']}%",
            f"z = {prop_res['z_stat']:.2f}, p = {prop_res['p_value']:.5f}",
            help="One-proportion Z-test comparing the observed 16.12% attrition rate against your chosen benchmark target.",
        )
        if prop_res["p_value"] < 0.05:
            st.success("Reject H0 at α = 0.05: Observed attrition differs significantly from the benchmark.")
        else:
            st.info("Fail to reject H0 at α = 0.05: Observed attrition is statistically consistent with the benchmark.")

    with hc2:
        st.markdown("#### Test 2: Mean Monthly Income vs. Target ($H_0: \\mu = \\mu_0$)")
        h0_inc = st.slider("Hypothesized Population Mean ($ USD)", 5500.0, 7500.0, 6500.0, step=50.0)
        ci_res = compute_confidence_interval_and_z(h0_mean=h0_inc)
        st.metric(
            "95% Confidence Interval",
            f"[${ci_res['ci_95_lower']:,.0f}, ${ci_res['ci_95_upper']:,.0f}]",
            f"z = {ci_res['z_stat']:.3f}, p = {ci_res['p_value']:.4f}",
            help="Range of plausible values for the true average monthly salary at 95% confidence; values outside indicate a significant difference.",
        )
        if ci_res["p_value"] < 0.05:
            st.warning("Reject H0 at α = 0.05: Sample mean differs significantly from hypothesized target.")
        else:
            st.success("Fail to reject H0 at α = 0.05: Hypothesized mean lies inside the 95% CI.")

# --- TAB 3 ---
with tab3:
    st.subheader("Central Limit Theorem (CLT) Resampling Demonstration")
    st.caption(
        "What this view shows: Draws 1,000 random samples to show how larger sample sizes shrink standard error (σ / √n) and make sample means bell-shaped."
    )
    clt_n = st.slider("Resample Size (n)", 10, 200, 30, step=10)
    clt_res = simulate_clt_sampling_means(sample_size=clt_n, n_trials=1000, seed=123)

    m1, m2, m3 = st.columns(3)
    m1.metric(
        "Mean of 1,000 Sample Means",
        f"${clt_res['mean_of_means_usd']:,.2f}",
        help="Average of 1,000 random sample means—converges closely to the true population mean ($6,502.93) per the Central Limit Theorem.",
    )
    m2.metric(
        "Empirical SD of Means",
        f"${clt_res['sd_of_means_usd']:,.2f}",
        help="Observed spread across the 1,000 simulated sample means.",
    )
    m3.metric(
        "Theoretical SE (σ / √n)",
        f"${clt_res['theoretical_se_usd']:,.2f}",
        help="Expected standard error formula (population SD divided by √n)—shrinks as sample size increases.",
    )

    fig_clt = go.Figure(go.Histogram(x=clt_res["sample_means"], nbinsx=35, marker_color=NAVY, opacity=0.82))
    fig_clt.update_layout(
        title=f"Sampling Distribution of Mean Monthly Income (1,000 Samples, n = {clt_n})",
        xaxis_title="Sample Mean Monthly Income (USD)",
        yaxis_title="Frequency",
        height=370,
        plot_bgcolor="white",
    )
    st.plotly_chart(fig_clt, use_container_width=True)

# --- TAB 4 ---
with tab4:
    st.subheader("Live Employee Attrition Risk Scorer (Logistic Upgrade Over Linear Probability Model)")
    st.caption(
        "What this view shows: Adjust compensation, tenure, overtime, and job satisfaction to see how a bounded logistic model estimates individual flight risk."
    )
    sc1, sc2 = st.columns(2)
    with sc1:
        inc_in = st.slider("Monthly Income ($ USD)", 1500.0, 20000.0, 4200.0, step=250.0)
        ten_in = st.slider("Years at Company", 0, 30, 2)
    with sc2:
        ot_in = st.checkbox("Works OverTime", value=True)
        sat_in = st.slider("Job Satisfaction (1 = Low, 4 = Very High)", 1, 4, 2)

    risk = score_employee_attrition_risk(inc_in, ten_in, ot_in, sat_in)
    st.metric(
        "Estimated Attrition Probability",
        f"{risk['attrition_probability_pct']:.1f}%",
        risk["risk_tier"],
        help="Bounded 0%–100% flight-risk probability from the logistic model based on income, tenure, overtime, and job satisfaction.",
    )
    st.caption(
        "Upgraded from the classroom Linear Probability Model (`lm(Attrition_binary ~ MonthlyIncome)`) "
        "to bounded Logistic Regression (`glm(..., family = binomial)` in R & `LogisticRegression` / `RandomForestClassifier` in Python)."
    )
