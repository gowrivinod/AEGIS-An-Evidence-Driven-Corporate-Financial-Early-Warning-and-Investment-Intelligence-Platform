# AEGIS — Industry Deep Dive Dashboard

A Streamlit dashboard focused on the **corporate credit risk assessment and financial distress intelligence industry**, supported by empirical findings from Track A (UCI Taiwanese Bankruptcy Prediction).

## What's included

- Industry overview and value chain
- Industry users and use cases
- Financial distress risk-driver framework
- Track A empirical evidence: medians, correlations, effect sizes and exploratory univariate AUC
- Category-level competitive landscape
- Industry opportunities, challenges and dataset limitations

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL printed in the terminal (usually http://localhost:8501).

## Deploy free using Streamlit Community Cloud

1. Create a GitHub repository and upload `app.py` and `requirements.txt`.
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Select the repository, branch and `app.py`.
4. Deploy.

## Evidence and interpretation notes

The dashboard uses the completed Track A EDA results supplied for this project:
- 6,819 observations, 95 predictors, 220 bankrupt observations (3.23%).
- Median profitability comparisons for ROA(A), ROA(B), ROA(C) and operating gross margin.
- Pearson correlations with the bankruptcy target.
- Selected Cohen's d effect sizes.
- Direction-adjusted exploratory univariate ROC-AUC values.

These univariate AUCs are **not** trained-model performance. Correlations are not causal. The UCI CSV has no usable sector labels or dated company-period sequence, so it cannot support sector bankruptcy-rate claims or warning lead-time validation. Track A probabilities must not be transferred to Track B SEC companies.

## Source

UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction
