# AEGIS
### Corporate Financial Intelligence & Investment Research Platform

**Monitoring Financial Health. Identifying Deterioration. Connecting Risk to Valuation.**

---

## 1. Project Overview

AEGIS is a research-oriented corporate financial intelligence platform designed to monitor the financial condition of US-listed non-financial companies over time.

The platform integrates SEC filing-based financial fundamentals, debt-servicing indicators, financial deterioration trajectories, anomaly signals, and evidence-linked alerts to provide a structured view of corporate financial health.

Beyond financial risk monitoring, AEGIS extends its analytical capabilities through three connected research layers:

- **Intrinsic Valuation:** Discounted Cash Flow (DCF) modelling to estimate intrinsic company value.
- **Industry & Peer Context:** Comparative analysis to understand company performance within its industry.
- **Investment Research:** Structured investment research outputs in the form of stock pitches.

AEGIS is built around one central principle:

> Every risk score, valuation assumption, and investment conclusion should be traceable to its underlying financial facts, calculation logic, source filing, or explicitly documented analyst assumption.

The platform aims to make financial intelligence transparent, interpretable, and evidence-driven rather than relying on opaque model outputs.

---

## 2. Project Architecture

AEGIS consists of two separately evaluated data tracks, supported by additional valuation and investment research modules.

### Track A — UCI Bankruptcy Benchmark

Track A uses the UCI bankruptcy benchmark dataset, which provides labelled, non-longitudinal financial data.

Its primary purpose is to support:

- Static bankruptcy classification.
- Exploratory data analysis.
- Financial feature analysis.
- Model development and evaluation.
- Model explainability and interpretation.

**Important methodological limitation:**

Track A is a static classification benchmark. It cannot independently validate bankruptcy warning lead time or the ability to identify financial deterioration before an event.

Its predicted probabilities must not be transferred directly to the SEC company universe.

### Track B — SEC Longitudinal Financial Intelligence

Track B uses SEC EDGAR company facts and filings to construct a longitudinal financial intelligence framework.

Unlike Track A, this track focuses on observing how a company's financial condition evolves over time through quarterly financial data.

Its core components include:

- SEC EDGAR financial data extraction.
- Quarterly financial panel construction.
- Financial and debt-servicing indicators.
- Financial deterioration trajectories.
- Hybrid financial and credit-risk index.
- Anomaly detection signals.
- Evidence-linked alerts.

The objective is to identify changes in corporate financial health and provide traceable evidence behind the observed risk signals.

---

## 3. Valuation & Investment Research Layer

The expanded AEGIS design introduces three connected analytical capabilities, primarily building on Track B.

### 3.1 Intrinsic Valuation — Discounted Cash Flow (DCF)

The DCF module estimates intrinsic company value using projected future cash flows and an appropriate discount rate.

It provides a structured framework for examining valuation assumptions and understanding how changes in key inputs affect estimated intrinsic value.

### 3.2 Industry & Peer Analysis

This layer introduces industry and peer context to support comparative financial analysis.

It helps place individual company performance within a broader industry setting rather than evaluating financial metrics in isolation.

### 3.3 Investment Research — Stock Pitch

The investment research layer translates financial analysis, valuation scenarios, and industry context into a structured stock pitch.

The objective is to connect quantitative analysis with a documented investment research narrative.

**Analytical distinction:**

Financial distress risk, intrinsic value, and investment attractiveness are three related but different questions.

A company with elevated financial risk is not automatically an unattractive investment, just as a company with low financial risk is not automatically undervalued.

AEGIS therefore keeps these outputs analytically distinct.

---

## 4. Core Analytical Philosophy

AEGIS follows an evidence-first approach to financial intelligence.

The platform is designed around the following principles:

1. **Traceability:** Financial outputs should connect to underlying facts, calculations, SEC filings, or documented assumptions.
2. **Transparency:** Risk indicators and valuation assumptions should be interpretable.
3. **Longitudinal Analysis:** Financial deterioration should be assessed through changes over time, not merely isolated financial observations.
4. **Analytical Separation:** Risk assessment, intrinsic valuation, and investment attractiveness should remain distinct outputs.
5. **Explicit Uncertainty:** Research conclusions and scenarios should communicate their limitations and assumptions.

---

## 5. Model Evaluation & Limitations

AEGIS is not designed to function as:

- A black-box bankruptcy predictor.
- A regulated credit rating.
- A guaranteed stock price target.
- An automatic buy/sell recommendation engine.

The first release focuses on presenting observed financial risk and research scenarios with explicit uncertainty.

Any future predictive claims would require:

- Independently defined outcome labels.
- Point-in-time backtesting.
- Out-of-sample evaluation.
- Appropriate validation of predictive performance and warning lead time.

Track A and Track B must be evaluated independently because their datasets, analytical objectives, and methodological limitations differ.

---

## 6. Technology & Data Sources

### Primary Data Source

**SEC EDGAR**

Track B uses SEC EDGAR company facts and filings as the foundation for constructing its longitudinal financial dataset.

### Benchmark Dataset

**UCI Bankruptcy Dataset**

Track A uses labelled bankruptcy benchmark data for static classification, exploratory analysis, and explainability.

### Technology Stack

The project repository includes Python-based application and data resources.

Specific libraries, frameworks, modelling algorithms, and supporting technologies should be documented here according to the final implementation.

---

## 7. Repository Structure

The repository is organised around the two independently evaluated tracks and their supporting resources.

```text
AEGIS/
│
├── Track_A/
│   ├── [Track A implementation files]
│   └── [Supporting resources]
│
├── Track_B/
│   ├── data/
│   │   ├── aegis_companies.csv
│   │   ├── aegis_company_facts.json
│   │   ├── aegis_quarterly_financials.csv
│   │   ├── aegis_raw_facts.csv
│   │   └── aegis_tag_audit.csv
│   │
│   ├── src/
│   ├── aegis-trackb/
│   ├── app.py
│   └── requirements.txt
│
├── assets/
│   ├── screenshots/
│   │   ├── industry-dashboard.png
│   │   ├── model-evaluation.png
│   │   └── application-preview.png
│   │
│   └── demo/
│
└── README.md
```

*Note: This is the proposed documentation structure. Update folder names and file locations to match the actual repository.*

---

## 8. Project Demonstration

A demonstration of the AEGIS platform, covering its major components, analytical workflow, and application outputs.

### Demo Video

**Watch the project demonstration:**

[▶ AEGIS — Project Demo](https://youtu.be/jsWAhpEG9Yw)

---

## 9. Screenshots & Visual Documentation

The following section presents visual previews of the platform and its analytical components.

### 9.1 Industry Dashboard

![AEGIS Industry Dashboard](assets/screenshots/industry-dashboard.jpeg)

### 9.2 Model Evaluation

![AEGIS Model Evaluation](assets/screenshots/model-evaluation.jpeg)

### 9.3 Application Interface

![AEGIS Application](assets/screenshots/application-preview.jpeg)

*Screenshots will be updated with the final application interface and project outputs.*

---

## 10. Future Research Directions

Potential extensions of AEGIS include:

- Expanding longitudinal financial monitoring across a broader universe of US-listed companies.
- Improving the robustness of financial deterioration and anomaly signals.
- Strengthening point-in-time validation and predictive evaluation.
- Enhancing DCF valuation scenarios and sensitivity analysis.
- Expanding industry and peer benchmarking.
- Developing more comprehensive evidence-linked investment research outputs.

---

## 11. Contributors

**AEGIS — Collaborative Research & Development Project**

- **Track A:** [Sammriddha Kar] — UCI Bankruptcy Benchmark.
- **Track B:** [Gowri Vinod] — SEC Longitudinal Financial Intelligence.

Both tracks contribute distinct analytical capabilities to the broader AEGIS research framework.

---

## 12. Disclaimer

AEGIS is an academic and research-oriented financial intelligence project.

Its outputs are intended to support financial analysis and research. They should not be interpreted as regulated credit ratings, guaranteed valuation estimates, or personalised investment recommendations.

All analytical conclusions are subject to data limitations, modelling assumptions, and uncertainty.

---

**AEGIS | Corporate Financial Intelligence & Investment Research | 2026**
