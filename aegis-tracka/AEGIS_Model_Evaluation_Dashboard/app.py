import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="AEGIS | Model Evaluation",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Styling ----------
st.markdown("""
<style>
    .block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 1450px;}
    .hero {
        padding: 1.5rem 1.7rem;
        border: 1px solid rgba(128,128,128,.25);
        border-radius: 16px;
        background: linear-gradient(120deg, rgba(35,76,120,.16), rgba(30,145,130,.08));
        margin-bottom: 1.2rem;
    }
    .eyebrow {font-size: .78rem; letter-spacing: .13em; font-weight: 700; opacity: .72;}
    .hero h1 {margin: .35rem 0 .4rem 0; font-size: 2.15rem;}
    .hero p {margin: 0; opacity: .82; font-size: 1rem;}
    .section-note {opacity: .72; font-size: .9rem;}
    .conclusion {
        padding: 1.15rem 1.25rem;
        border: 1px solid rgba(128,128,128,.28);
        border-radius: 12px;
        margin: .5rem 0 1rem 0;
    }
    div[data-testid="stMetric"] {
        border: 1px solid rgba(128,128,128,.22);
        padding: 14px 16px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ---------- Source results ----------
CONFUSION = {
    "XGBoost": {"threshold": 0.30, "TP": 94, "FP": 113, "TN": 5166, "FN": 82},
    "Gradient Boosting": {"threshold": 0.15, "TP": 109, "FP": 169, "TN": 5110, "FN": 67},
    "Random Forest": {"threshold": 0.20, "TP": 103, "FP": 170, "TN": 5109, "FN": 73},
}

CV = {
    "Gradient Boosting": {"mean": 0.4765, "std": 0.0519, "train": 0.7654, "gap": 0.2889},
    "XGBoost": {"mean": 0.4660, "std": 0.0720, "train": 1.0000, "gap": 0.5340},
    "Random Forest": {"mean": 0.4545, "std": 0.0545, "train": 0.9318, "gap": 0.4773},
}

def calculate_metrics(name, d):
    tp, fp, tn, fn = d["TP"], d["FP"], d["TN"], d["FN"]
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    f1 = 2 * precision * recall / (precision + recall)
    specificity = tn / (tn + fp)
    accuracy = (tp + tn) / (tp + fp + tn + fn)
    return {
        "Model": name,
        "Threshold": d["threshold"],
        "Precision": precision,
        "Recall": recall,
        "F1-score": f1,
        "Specificity": specificity,
        "Accuracy": accuracy,
        "True Positives": tp,
        "False Positives": fp,
        "True Negatives": tn,
        "False Negatives": fn,
    }

metrics = pd.DataFrame([calculate_metrics(k, v) for k, v in CONFUSION.items()])
model_order = ["XGBoost", "Gradient Boosting", "Random Forest"]
metrics["Model"] = pd.Categorical(metrics["Model"], model_order, ordered=True)
metrics = metrics.sort_values("Model")

# ---------- Sidebar ----------
st.sidebar.markdown("## AEGIS")
st.sidebar.caption("Financial Distress Intelligence")
page = st.sidebar.radio(
    "Dashboard sections",
    ["Executive Summary", "Confusion Matrices", "Performance Comparison", "Cross-Validation", "Conclusion & Caveats"],
)
st.sidebar.divider()
st.sidebar.caption("Track A · UCI Taiwanese Bankruptcy Prediction")
st.sidebar.caption("Static classification benchmark")

# ---------- Header ----------
st.markdown("""
<div class="hero">
  <div class="eyebrow">AEGIS · TRACK A EVIDENCE</div>
  <h1>Model Evaluation & Selection</h1>
  <p>Comparative assessment of the three shortlisted bankruptcy-classification models.</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Evaluation basis: out-of-fold predictions on the training set (5,455 observations; "
    "176 bankruptcy cases). Thresholds are the selected F1-maximising values from the model-development process."
)

if page == "Executive Summary":
    st.subheader("At-a-glance performance")

    best_f1 = metrics.loc[metrics["F1-score"].idxmax()]
    best_recall = metrics.loc[metrics["Recall"].idxmax()]
    best_precision = metrics.loc[metrics["Precision"].idxmax()]

    c1, c2, c3 = st.columns(3)
    c1.metric("Highest F1-score", f'{best_f1["F1-score"]:.2%}', str(best_f1["Model"]))
    c2.metric("Highest recall", f'{best_recall["Recall"]:.2%}', str(best_recall["Model"]))
    c3.metric("Highest precision", f'{best_precision["Precision"]:.2%}', str(best_precision["Model"]))

    st.subheader("Model scorecard")
    show = metrics[["Model", "Threshold", "Precision", "Recall", "F1-score", "Specificity", "Accuracy"]].copy()
    st.dataframe(
        show.style.format({
            "Threshold": "{:.2f}", "Precision": "{:.2%}", "Recall": "{:.2%}",
            "F1-score": "{:.2%}", "Specificity": "{:.2%}", "Accuracy": "{:.2%}"
        }),
        use_container_width=True, hide_index=True
    )

    st.subheader("What stands out?")
    left, right = st.columns(2)
    with left:
        st.markdown("""
        **XGBoost — strongest balanced result**
        - Highest F1-score: **49.09%**
        - Highest precision: **45.41%**
        - Fewest false positives: **113**
        """)
    with right:
        st.markdown("""
        **Gradient Boosting — strongest recall**
        - Highest recall: **61.93%**
        - Most bankrupt cases identified: **109 of 176**
        - Fewest missed bankruptcy cases: **67**
        """)

    st.info(
        "The preferred model depends on the relative business cost of a missed bankruptcy "
        "versus an unnecessary risk alert. XGBoost is the balanced choice in this comparison; "
        "Gradient Boosting is the recall-oriented alternative."
    )

elif page == "Confusion Matrices":
    st.subheader("Confusion matrix comparison")
    st.markdown(
        "Rows show actual outcomes and columns show predicted outcomes. "
        "Class 1 represents a bankrupt company; class 0 represents a non-bankrupt company."
    )

    fig = make_subplots(
        rows=1, cols=3,
        subplot_titles=[f"{m} · threshold {CONFUSION[m]['threshold']:.2f}" for m in model_order],
        horizontal_spacing=0.10
    )
    for i, model in enumerate(model_order, start=1):
        d = CONFUSION[model]
        z = [[d["TN"], d["FP"]], [d["FN"], d["TP"]]]
        fig.add_trace(
            go.Heatmap(
                z=z,
                x=["Predicted<br>non-bankrupt", "Predicted<br>bankrupt"],
                y=["Actual<br>non-bankrupt", "Actual<br>bankrupt"],
                text=[[f"{x:,}" for x in row] for row in z],
                texttemplate="%{text}",
                colorscale="Blues",
                showscale=False,
                hovertemplate="Count: %{z:,}<extra></extra>",
            ),
            row=1, col=i
        )
    fig.update_layout(height=440, margin=dict(l=15, r=15, t=75, b=90), font=dict(size=11))
    fig.update_xaxes(tickangle=-12)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Confusion matrix counts")
    count_df = metrics[["Model", "True Positives", "False Positives", "True Negatives", "False Negatives"]]
    st.dataframe(count_df, use_container_width=True, hide_index=True)

    st.markdown("""
    | Outcome | Meaning |
    |---|---|
    | True Positive (TP) | Bankrupt company correctly flagged |
    | False Positive (FP) | Non-bankrupt company incorrectly flagged |
    | True Negative (TN) | Non-bankrupt company correctly identified |
    | False Negative (FN) | Bankrupt company missed by the model |
    """)

elif page == "Performance Comparison":
    st.subheader("Threshold-based performance")
    plot_df = metrics.melt(
        id_vars=["Model"],
        value_vars=["Precision", "Recall", "F1-score", "Specificity", "Accuracy"],
        var_name="Metric", value_name="Score"
    )
    fig = px.bar(
        plot_df, x="Model", y="Score", color="Metric", barmode="group",
        text=plot_df["Score"].map(lambda x: f"{x:.1%}"),
        category_orders={"Model": model_order},
        title="Performance metrics at selected thresholds"
    )
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_layout(
        height=520, yaxis=dict(title="Score", tickformat=".0%", range=[0, 1.12]),
        xaxis_title="", legend_title="Metric", margin=dict(t=70, b=30)
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Detailed metric table")
    st.dataframe(
        metrics.style.format({
            "Threshold": "{:.2f}", "Precision": "{:.2%}", "Recall": "{:.2%}",
            "F1-score": "{:.2%}", "Specificity": "{:.2%}", "Accuracy": "{:.2%}"
        }),
        use_container_width=True, hide_index=True
    )

    st.caption(
        "Accuracy is included for completeness, but should not be used alone because "
        "the dataset is highly imbalanced."
    )

elif page == "Cross-Validation":
    st.subheader("Cross-validation and generalisation")
    cv_df = pd.DataFrame.from_dict(CV, orient="index").reset_index(names="Model")
    cv_df["Model"] = pd.Categorical(cv_df["Model"], model_order, ordered=True)
    cv_df = cv_df.sort_values("Model")

    c1, c2, c3 = st.columns(3)
    top_cv = max(CV.items(), key=lambda x: x[1]["mean"])
    smallest_gap = min(CV.items(), key=lambda x: x[1]["gap"])
    lowest_std = min(CV.items(), key=lambda x: x[1]["std"])
    c1.metric("Highest mean CV PR-AUC", f'{top_cv[1]["mean"]:.4f}', top_cv[0])
    c2.metric("Smallest train–CV gap", f'{smallest_gap[1]["gap"]:.4f}', smallest_gap[0])
    c3.metric("Lowest CV standard deviation", f'{lowest_std[1]["std"]:.4f}', lowest_std[0])

    cv_long = cv_df.melt(
        id_vars="Model", value_vars=["mean", "train"],
        var_name="Dataset split", value_name="PR-AUC"
    )
    cv_long["Dataset split"] = cv_long["Dataset split"].map(
        {"mean": "Cross-validation", "train": "Training"}
    )
    fig = px.bar(
        cv_long, x="Model", y="PR-AUC", color="Dataset split", barmode="group",
        category_orders={"Model": model_order},
        title="Training vs cross-validation PR-AUC"
    )
    fig.update_layout(height=430, yaxis=dict(range=[0, 1.05]), xaxis_title="")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Cross-validation summary")
    st.dataframe(
        cv_df.rename(columns={
            "mean": "Mean CV PR-AUC", "std": "CV standard deviation",
            "train": "Training PR-AUC", "gap": "Train–CV gap"
        }).style.format({
            "Mean CV PR-AUC": "{:.4f}", "CV standard deviation": "{:.4f}",
            "Training PR-AUC": "{:.4f}", "Train–CV gap": "{:.4f}"
        }),
        use_container_width=True, hide_index=True
    )

    st.warning(
        "All three models show a training-to-validation gap. XGBoost has the largest "
        "gap (0.5340), while Gradient Boosting has the smallest gap (0.2889) and the "
        "highest mean CV PR-AUC (0.4765). The PR-AUC difference between Gradient Boosting "
        "and XGBoost is small, so this is not a decisive separation."
    )

elif page == "Conclusion & Caveats":
    st.subheader("Final model selection")
    st.markdown("""
    <div class="conclusion">
      <h3>Preferred balanced model: XGBoost · threshold 0.30</h3>
      XGBoost records the highest F1-score (49.09%) and precision (45.41%) in the
      selected-threshold out-of-fold comparison. It also produces the fewest false
      positives (113). It is therefore the preferred balanced option when both
      missed bankruptcy cases and unnecessary risk flags matter.
    </div>
    <div class="conclusion">
      <h3>Recall-oriented alternative: Gradient Boosting · threshold 0.15</h3>
      Gradient Boosting identifies 109 of the 176 bankruptcy cases, giving the highest
      recall (61.93%) and the fewest false negatives (67). This may be preferable when
      missing a distressed company is considered particularly costly, accepting more
      false-positive alerts (169).
    </div>
    <div class="conclusion">
      <h3>Random Forest · threshold 0.20</h3>
      Random Forest achieves a 45.88% F1-score and 58.52% recall. It does not lead on
      the main threshold-based metrics in this comparison.
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Interpretation and limitations")
    st.markdown("""
    - **No universal winner:** the preferred model depends on the relative costs of
      false negatives and false positives.
    - **Model-development estimates:** these confusion matrices come from out-of-fold
      predictions on the training set, not from an independent external validation set.
    - **Selection optimism:** hyperparameters and thresholds were selected using the
      same training data and cross-validation process. This can make the reported
      out-of-fold results optimistic.
    - **Overfitting signal:** the training-to-validation PR-AUC gaps indicate that
      generalisation requires further scrutiny.
    - **Dataset scope:** the UCI Taiwanese dataset is a historical, static
      classification benchmark. It does not establish warning lead time, causal
      relationships, or performance on today's companies or other sectors.
    """)

    st.info(
        "Recommended next validation step: nested cross-validation, followed by "
        "evaluation on a genuinely independent dataset if available. Revisit the "
        "threshold after defining the business cost of false alerts and missed cases."
    )

st.divider()
st.caption(
    "AEGIS · Track A evidence | UCI Taiwanese Bankruptcy Prediction dataset | "
    "Model-development comparison, not investment advice or a live credit-risk rating."
)
