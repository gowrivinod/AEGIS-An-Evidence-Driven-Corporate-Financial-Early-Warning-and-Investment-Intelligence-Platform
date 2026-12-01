# AEGIS — Model Evaluation Dashboard

A standalone Streamlit dashboard comparing the shortlisted bankruptcy-classification
models used in AEGIS Track A.

## What's included

- `app.py` — complete Streamlit dashboard
- `requirements.txt` — Python dependencies
- `README.md` — setup and usage instructions

## Dashboard sections

1. Executive Summary
2. Confusion Matrices
3. Performance Comparison
4. Cross-Validation
5. Conclusion & Caveats

## Requirements

- Python 3.9 or newer
- Internet connection for the initial package installation

## Run locally

Extract the ZIP, open a terminal in the extracted `AEGIS_Model_Evaluation_Dashboard`
folder, and run:

```bash
python -m venv .venv
```

Activate the environment:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```bat
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Install dependencies and launch:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will provide a local URL, normally `http://localhost:8501`.

## Data and metric notes

The dashboard contains the model results supplied for this AEGIS analysis:

- XGBoost: threshold 0.30; TP=94, FP=113, TN=5166, FN=82
- Gradient Boosting: threshold 0.15; TP=109, FP=169, TN=5110, FN=67
- Random Forest: threshold 0.20; TP=103, FP=170, TN=5109, FN=73

The confusion matrices represent out-of-fold predictions on the training set
(5,455 observations, including 176 bankruptcy cases). Precision, recall, F1-score,
specificity and accuracy are calculated directly from these counts.

The cross-validation summary uses the previously reported model-development results:

| Model | Mean CV PR-AUC | CV Std. Dev. | Training PR-AUC | Train–CV Gap |
|---|---:|---:|---:|---:|
| Gradient Boosting | 0.4765 | 0.0519 | 0.7654 | 0.2889 |
| XGBoost | 0.4660 | 0.0720 | 1.0000 | 0.5340 |
| Random Forest | 0.4545 | 0.0545 | 0.9318 | 0.4773 |

## Important methodological caveat

Hyperparameters and classification thresholds were selected using the same training
data and cross-validation process. Therefore, the out-of-fold estimates may be
optimistic. The original test set has also been inspected during model development;
it should not be described as an untouched final holdout. Nested cross-validation
or a genuinely independent external dataset would provide stronger validation.

The UCI Taiwanese Bankruptcy Prediction dataset is a historical static classification
benchmark. These results do not establish bankruptcy warning lead time, causality,
or performance on current companies or other sectors.
