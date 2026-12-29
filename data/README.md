# Dataset Download Instructions

Raw third-party Kaggle CSV files are excluded from version control.

- **Dataset:** IBM HR Analytics Employee Attrition & Performance (`1,470` rows, `35` columns, USD `$` currency)
- **Official Source:** [Kaggle — pavansubhasht/ibm-hr-analytics-attrition-dataset](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- **Expected Path:** `data/HR-Employee-Attrition.csv`

Both `r_scripts/ibm_hr_attrition_analysis.R` and `python/ibm_hr_attrition_ml.py` load from `data/HR-Employee-Attrition.csv` automatically. The Streamlit app (`streamlit_app.py`) works immediately with zero downloads using the verified summary statistics and an optional CSV upload or calibrated synthetic mode.
