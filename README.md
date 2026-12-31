# IBM HR Employee Attrition: Statistical Inference & ML Suite (R + Python)

[![Live Interactive App](https://img.shields.io/badge/Streamlit-People%20Analytics%20Workbench-FF4B4B?logo=streamlit&logoColor=white)](https://ibm-hr-attrition-r-python-analytics.streamlit.app)
[![R](https://img.shields.io/badge/R-dplyr%20%7C%20ggplot2%20%7C%20glm-276DC3?logo=r&logoColor=white)](r_scripts/ibm_hr_attrition_analysis.R)
[![Python](https://img.shields.io/badge/Python-pandas%20%7C%20seaborn%20%7C%20sklearn-3776AB?logo=python&logoColor=white)](python/ibm_hr_attrition_ml.py)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-2E7D32?logo=pytest&logoColor=white)](tests/test_hr_attrition.py)

> **Live Interactive Dashboard:** [IBM HR People Analytics Workbench](https://ibm-hr-attrition-r-python-analytics.streamlit.app)

A dual-language **People Analytics & Statistical Modeling** project built in **R** and **Python** across **1,470 employee records** from the IBM HR Analytics dataset. It pairs classical inferential statistics (Welch $t$-test, one-proportion Z-test, 95% Confidence Intervals, ANOVA, and Central Limit Theorem resampling) with class-balanced machine learning (`LogisticRegression` and `RandomForestClassifier`) to pinpoint what drives voluntary turnover and help HR teams prioritize retention spend.

| Project Snapshot | Details |
|---|---|
| **Business Domain** | People Analytics, Compensation Equity & Employee Retention |
| **Dataset Scope** | `N = 1,470` employees (`1,233` retained · `237` leavers · `16.12%` attrition rate · USD currency) |
| **Core Tools** | R (`dplyr`, `ggplot2`, `t.test`, `prop.test`, `aov`, `glm`), Python (`pandas`, `scipy`, `matplotlib`, `seaborn`, `scikit-learn`, `streamlit`, `pytest`) |
| **Primary Deliverable** | Dual R/Python statistical & ML pipelines, 4 analytical charts, walkthrough notebook, and a 4-tab Streamlit Workbench |
| **Key Business Insight** | Leavers earn **`$2,046/month` less** than stayers (`$4,787` vs. `$6,833`, `p < 0.001`), and **`67.5%`** of all departures earn below the `$4,919` company median |

---

## 1. Business Context & Problem Statement

Voluntary employee turnover creates steep recruiting, onboarding, and productivity costs. Rather than guessing why employees leave, HR leaders need rigorous answers to three questions:
1. **Is our 16.12% attrition rate statistically better than a 20% industry alert threshold?**
2. **Does compensation genuinely separate stayers from leavers, or is the difference just random noise?**
3. **How can we score individual flight risk reliably without the probability flaws of simple linear models?**

---

## 2. What I Did, How I Did It & Business Impact

- **Quantified compensation and attrition drivers across `N = 1,470` records in both R and Python:** Proved a statistically significant **`$2,046/month` pay gap** between stayers (`$6,833`) and leavers (`$4,787`, Welch $t$-test `p < 0.001`), and found that **160 of 237 leavers (`67.5%`)** earned below the `$4,919` median monthly income.
- **Validated normal-theory inference on skewed salary data:** Built a 1,000-trial **Central Limit Theorem (CLT)** resampling experiment demonstrating that increasing sample size from `n = 30` to `n = 100` reduces standard error by **~1.83×**, confirming our 95% confidence intervals (`[$6,262, $6,744]`) are mathematically sound.
- **Upgraded modeling rigor from classroom linear baselines to production-grade classifiers:** Replaced a Linear Probability Model (`lm`)—which can output impossible probabilities below `0%` or above `100%`—with bounded **Logistic Regression (`glm(..., family = binomial)` in R)** and **class-balanced Logistic Regression + Random Forest pipelines (`scikit-learn`) in Python**, while standardizing currency to USD (`$`) and removing hardcoded local paths.
- **Delivered an interactive HR workbench & automated verification:** Built a 4-tab Streamlit app (`streamlit_app.py`) featuring live hypothesis calculators, a CLT simulator, and an attrition risk scorer, backed by `pytest` math and hygiene guards ([tests/test_hr_attrition.py](tests/test_hr_attrition.py)) and a walkthrough notebook ([notebooks/ibm_hr_attrition_analysis.ipynb](notebooks/ibm_hr_attrition_analysis.ipynb)).

---

## 3. End-to-End Analytical Workflow

```mermaid
flowchart LR
    A["1. HR Dataset & Cleaning<br/>N = 1,470 Employees<br/>USD Currency Standardized"] --> B["2. Inferential Testing<br/>Proportion Z-Test, Welch t-Test<br/>95% CI & ANOVA (R + Python)"]
    B --> C["3. CLT Validation<br/>1,000 Resampling Trials<br/>SE Decay (n=30 → n=100)"]
    C --> D["4. Predictive Modeling<br/>Logistic glm() in R &<br/>Balanced LR + RF in Python"]
    D --> E["5. Executive Delivery<br/>4 Charts + Notebook +<br/>4-Tab Streamlit Workbench"]
```

1. **Data Standardization:** Cleaned paths to relative `data/HR-Employee-Attrition.csv` and aligned all income metrics to USD (`$`).
2. **Hypothesis Testing:** Tested overall attrition against a 20% benchmark (`z = -3.72, p = 0.0002`), validated mean monthly income against `$6,500` (`p = 0.981`), and compared stayer vs. leaver compensation (`p < 0.001`).
3. **CLT Resampling:** Simulated 1,000 sampling distributions to verify standard error shrinkage ($\sigma / \sqrt{n}$) on right-skewed income data.
4. **Classification Upgrade:** Implemented bounded Logistic Regression in R and class-balanced Logistic Regression + Random Forest in Python to handle the `84% / 16%` class imbalance.
5. **Interactive Delivery & Testing:** Packaged verified benchmarks, interactive calculators, and risk scoring into `streamlit_app.py` with automated `pytest` checks.

---

## 4. Key Concepts Explained Simply

- **One-Proportion Z-Test:** Checks whether an observed company rate (like `16.12%` attrition) is meaningfully different from a management target (`20%`), rather than due to chance.
- **Welch Two-Sample t-Test:** Compares the average pay of two groups (employees who stayed vs. those who left) accurately even when group sizes and salary spreads differ.
- **95% Confidence Interval (CI):** A realistic range (`$6,262` to `$6,744`) that tells management where the true workforce average likely sits.
- **Central Limit Theorem (CLT):** Explains why averages from sufficiently large samples form a predictable bell curve even when individual salaries are heavily skewed—making statistical tests trustworthy.
- **Logistic Regression vs. Linear Probability Model:** Logistic Regression keeps predicted leave probabilities strictly between `0%` and `100%` (unlike simple linear regression), making it the right baseline for yes/no retention modeling.
- **Class-Imbalance Balancing:** Adjusts model weights so the algorithm pays fair attention to the smaller group of leavers (`16.1%`) instead of just guessing "everyone stays."

---

## 5. Verified Key Results (`N = 1,470`, USD)

| Analytical Metric / Test | Verified Result | Business Takeaway |
|---|---|---|
| **Overall Attrition Rate** | **16.12%** (`237` left / `1,233` stayed) | Significantly below 20% alert benchmark (`z = -3.72`, `p = 0.0002`) |
| **Below-Median Pay Concentration** | **160 / 237 leavers (`67.5%`)** | Over two-thirds of departures earn below the `$4,919` median |
| **Stayer vs. Leaver Mean Pay** | **`$6,833` vs. `$4,787`** (`$2,046` gap) | Highly significant Welch $t$-test (`p < 0.001`) — retention should focus on early-career & lower-band roles |
| **Income Dispersion & 95% CI** | Mean **`$6,502.93`**, CV **`0.724`** | 95% CI `[$6,262, $6,744]`; Z-test vs. `$6,500` (`p = 0.981`) |
| **Central Limit Theorem (1,000 runs)** | `n = 30 → n = 100` cuts SE by **~1.83×** | Validates normal-theory inference on right-skewed pay data |

---

## 6. Visual Highlights

### Attrition Overview & Below-Median Pay Concentration
![Attrition Overview](assets/charts/01_attrition_and_pay_concentration.png)
*Two-thirds (`67.5%`) of all departures occur among employees earning below the `$4,919` company median.*

### Monthly Income Benchmarks (USD)
![Income Benchmarks USD](assets/charts/02_income_benchmarks_usd.png)
*Stayers average `$2,046/month` more than leavers, highlighting compensation band pressure as a major turnover driver.*

### Inferential Statistics Scorecard
![Hypothesis Testing Scorecard](assets/charts/03_hypothesis_testing_scorecard.png)
*Side-by-side summary of proportion, mean, and stayer-vs-leaver hypothesis tests with significance thresholds.*

### Central Limit Theorem: Standard Error Decay
![CLT Standard Error Decay](assets/charts/04_clt_standard_error_decay.png)
*Empirical resampling confirms that larger sample sizes tighten standard error in line with $\sigma / \sqrt{n}$.*

---

## 7. Repository Structure & Quick Start

```text
IBM-HR-Attrition-R-Python-Analytics/
├── assets/charts/                       # 4 verified analytical charts (1280×720 PNG)
│   ├── 01_attrition_and_pay_concentration.png
│   ├── 02_income_benchmarks_usd.png
│   ├── 03_hypothesis_testing_scorecard.png
│   └── 04_clt_standard_error_decay.png
├── data/
│   └── README.md                        # Official Kaggle IBM HR dataset download guide
├── docs/
│   └── gemini_notebook_upload_pack.md
├── notebooks/
│   └── ibm_hr_attrition_analysis.ipynb  # Walkthrough Jupyter notebook
├── python/
│   └── ibm_hr_attrition_ml.py           # pandas, scipy, seaborn, matplotlib & sklearn ML pipeline
├── r_scripts/
│   └── ibm_hr_attrition_analysis.R      # Cleaned R inferential stats, CLT & Logistic glm()
├── scripts/
│   └── generate_charts.ps1              # Chart generator
├── src/
│   ├── __init__.py
│   └── hr_attrition_engine.py           # Pure-Python stats, CLT & risk-scoring engine
├── tests/
│   └── test_hr_attrition.py             # Pytest math, R/Python hygiene & privacy guards
├── streamlit_app.py                     # 4-tab interactive People Analytics Workbench
├── requirements.txt
├── .gitattributes
├── .gitignore
└── README.md
```

### Quick Start
```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py

# With Kaggle CSV placed in data/HR-Employee-Attrition.csv:
python python/ibm_hr_attrition_ml.py
Rscript r_scripts/ibm_hr_attrition_analysis.R
```

---

## 8. Role Attribution & Limitations

- **Role:** **Group Leader / Lead People Analytics Analyst** (MBA People Analytics). Led statistical hypothesis testing, R and Python implementations, and classification upgrades.
- **Limitations:** Raw Kaggle CSV is omitted (download instructions in [data/README.md](data/README.md)); the Streamlit risk calculator is an illustrative calibrated logistic scorer designed for interactive exploration rather than live HR scoring.
