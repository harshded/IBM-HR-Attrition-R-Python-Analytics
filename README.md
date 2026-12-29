# IBM HR Employee Attrition: Statistical Inference & ML Suite (R + Python)

> **Dual-Language People Analytics Portfolio Project — R (`dplyr`, `ggplot2`, Hypothesis Tests, CLT, Logistic `glm`) + Python (`pandas`, `scipy`, `matplotlib`, `seaborn`, `scikit-learn`) + Interactive Streamlit Workbench**

[![Live Interactive App](https://img.shields.io/badge/Streamlit-People%20Analytics%20Workbench-FF4B4B?logo=streamlit&logoColor=white)](https://ibm-hr-attrition-r-python-analytics.streamlit.app)
[![R](https://img.shields.io/badge/R-dplyr%20%7C%20ggplot2%20%7C%20glm-276DC3?logo=r&logoColor=white)](r_scripts/ibm_hr_attrition_analysis.R)
[![Python](https://img.shields.io/badge/Python-pandas%20%7C%20seaborn%20%7C%20sklearn-3776AB?logo=python&logoColor=white)](python/ibm_hr_attrition_ml.py)

> **Live Interactive Dashboard:** [`IBM HR Employee Attrition`](https://ibm-hr-attrition-r-python-analytics.streamlit.app)  

---

## Executive Impact & Contribution Highlights

- **Quantified** workforce attrition drivers across `N = 1,470` IBM HR records in **both R and Python** (`pandas`, `scipy`, `matplotlib`, `seaborn`, `scikit-learn`), proving a statistically significant **`$2,046/mo` stayer-vs-leaver pay gap** (`p < 0.001`) and `67.5%` below-median leaver concentration.
- **Upgraded** binary attrition modeling from a classroom Linear Probability Model (`lm`) to proper **Logistic Regression (`glm` in R)** and **class-balanced Logistic Regression + Random Forest pipelines in Python** while standardizing currency to USD (`$`).
- **Delivered** an interactive 4-tab **Streamlit People Analytics Workbench**, CLT resampling lab, `pytest` suite, and a walkthrough notebook ([ibm_hr_attrition_analysis.ipynb](notebooks/ibm_hr_attrition_analysis.ipynb)).

---

## 1. Overview & Business Problem

Employee attrition carries high replacement, onboarding, and productivity costs. Using the **IBM HR Analytics dataset (`N = 1,470`)**, this project combines classical **inferential statistics** (Welch $t$-test, one-proportion Z-test, 95% Confidence Intervals, ANOVA, Central Limit Theorem resampling) with **predictive classification** (`LogisticRegression` & `RandomForestClassifier` with class-imbalance balancing) in both **R** and **Python**.

**Key Engineering Upgrades Over Original Coursework:**
- Removed hardcoded `setwd()` Windows paths → clean relative `data/HR-Employee-Attrition.csv` with Kaggle link ([data/README.md](data/README.md)).
- Standardized currency consistently to **USD (`$`)** matching the official IBM HR dataset schema.
- Upgraded binary attrition modeling from a classroom Linear Probability Model (`lm`) to proper **Logistic Regression (`glm(..., family = binomial)` in R)** and **balanced Logistic Regression + Random Forest pipelines (`scikit-learn`) in Python** with `pandas`, `scipy`, `matplotlib`, and `seaborn`.

---

## 2. Verified Key Results (`N = 1,470`, USD)

| Analytical Metric / Test | Verified Result | Business Takeaway |
|---|---|---|
| **Overall Attrition Rate** | **16.12%** (`237` left / `1,233` stayed) | Significantly below 20% benchmark (`z = -3.72`, `p = 0.0002`) |
| **Below-Median Pay Concentration** | **160 / 237 leavers (`67.5%`)** | Over two-thirds of departures earn below the `$4,919` median |
| **Stayer vs. Leaver Mean Pay** | **`$6,833` vs. `$4,787`** (`$2,046` gap) | Highly significant Welch $t$-test (`p < 0.001`) |
| **Income Dispersion & 95% CI** | Mean **`$6,502.93`**, CV **`0.724`** | 95% CI `[$6,262, $6,744]`; Z-test vs `$6,500` (`p = 0.981`) |
| **Central Limit Theorem (1,000 runs)** | `n = 30 → n = 100` cuts SE by **~1.83x** | Validates normal-theory inference on right-skewed pay data |

---

## 3. Visual Highlights

### Attrition Overview & Below-Median Pay Concentration
![Attrition Overview](assets/charts/01_attrition_and_pay_concentration.png)

### Monthly Income Benchmarks (USD)
![Income Benchmarks USD](assets/charts/02_income_benchmarks_usd.png)

### Inferential Statistics Scorecard
![Hypothesis Testing Scorecard](assets/charts/03_hypothesis_testing_scorecard.png)

### Central Limit Theorem: Standard Error Decay
![CLT Standard Error Decay](assets/charts/04_clt_standard_error_decay.png)

---

## 4. Repository Structure

```text
10-ibm-hr-attrition-r-and-python/
├── r_scripts/
│   └── ibm_hr_attrition_analysis.R      # Cleaned R inferential stats, CLT & Logistic glm()
├── python/
│   └── ibm_hr_attrition_ml.py           # Full pandas, scipy, matplotlib, seaborn & sklearn pipeline
├── src/
│   ├── __init__.py
│   └── hr_attrition_engine.py           # Pure-Python stats, CLT & risk-scoring engine
├── streamlit_app.py                     # 4-tab interactive People Analytics Workbench
├── tests/
│   └── test_hr_attrition.py             # Pytest math, R/Python hygiene & PII guards
├── scripts/
│   └── generate_charts.ps1              # Publication-grade PNG chart generator
├── assets/charts/                       # 4 verified analytical charts (1280x720 PNG)
├── data/README.md                       # Official Kaggle IBM HR dataset download instructions
├── docs/gemini_notebook_upload_pack.md  # NotebookLM interview prep pack
├── requirements.txt
└── .gitignore
```

---

## 5. Quick Start

```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
# With Kaggle CSV placed in data/HR-Employee-Attrition.csv:
python python/ibm_hr_attrition_ml.py
Rscript r_scripts/ibm_hr_attrition_analysis.R
```

---

## 6. Role Attribution & Limitations
- **Role:** **Group Leader / Lead People Analytics Analyst (MBA Group Project)** — led the statistical hypothesis testing, R/Python implementation, and modeling upgrades.
- **Limitations:** Raw Kaggle CSV is omitted (download link in [data/README.md](data/README.md)); the Streamlit risk calculator is an illustrative calibrated logistic scorer for interactive exploration.