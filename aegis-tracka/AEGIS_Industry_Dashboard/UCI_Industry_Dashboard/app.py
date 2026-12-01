import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="AEGIS | Industry Deep Dive",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Evidence from completed Track A EDA
# -----------------------------
MEDIANS = pd.DataFrame({
    "Indicator": ["ROA (A)", "ROA (B)", "ROA (C)", "Operating gross margin"],
    "Non-bankrupt": [0.5612, 0.5536, 0.5043, 0.6062],
    "Bankrupt": [0.4902, 0.4886, 0.4413, 0.5988],
})

CORRELATIONS = pd.DataFrame({
    "Indicator": [
        "Net income / total assets",
        "Debt ratio",
        "Net worth / assets",
        "Current liabilities / assets",
        "Borrowing dependency",
    ],
    "Correlation": [-0.3155, 0.2502, -0.2502, 0.1945, 0.1765],
})

EFFECT_SIZES = pd.DataFrame({
    "Indicator": [
        "Net income / total assets",
        "ROA (A)",
        "ROA (B)",
        "ROA (C)",
        "Net worth / assets",
        "Debt ratio",
    ],
    "Cohen's d": [-1.881, -1.669, -1.606, -1.529, -1.462, 1.462],
})

AUC = pd.DataFrame({
    "Indicator": [
        "Persistent EPS (last four seasons)",
        "Net income / total assets",
        "Net profit before tax / paid-in capital",
        "Per-share net profit before tax",
        "Retained earnings / total assets",
        "Total debt / total net worth",
        "Debt ratio",
    ],
    "Direction-adjusted univariate AUC": [0.8892, 0.8828, 0.8808, 0.8797, 0.8750, 0.8583, 0.8549],
})

st.markdown("""
<style>
    .main {background-color: #f7f9fc;}
    .block-container {padding-top: 1.5rem; padding-bottom: 2.5rem;}
    .hero {
        padding: 1.35rem 1.5rem;
        border-radius: 16px;
        background: linear-gradient(115deg, #102a43 0%, #1f5673 65%, #2d7180 100%);
        color: white;
        margin-bottom: 1rem;
    }
    .hero h1 {color: white; margin: 0 0 .3rem 0;}
    .hero p {color: #e6f1f5; margin: 0;}
    .note {
        padding: .85rem 1rem;
        border-left: 4px solid #d49b32;
        background: #fff8e8;
        border-radius: 7px;
        color: #4d4433;
        margin: .6rem 0 1rem 0;
    }
    .small-muted {color: #64748b; font-size: .88rem;}
    div[data-testid="stMetric"] {
        background: blue; border: 1px solid #e5eaf0;
        padding: 14px 16px; border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 📊 AEGIS")
    st.caption("Industry research · Track A evidence")
    page = st.radio(
        "Navigate",
        [
            "Industry overview",
            "Industry demand & use cases",
            "Financial distress risk drivers",
            "Track A empirical evidence",
            "Competitive landscape",
            "Opportunities & limitations",
        ],
    )
    st.divider()
    st.caption("Evidence base")
    st.markdown("**UCI Taiwanese Bankruptcy Prediction**")
    st.caption("Historical dataset · 1999–2009 source period")
    st.caption("6,819 observations · 95 predictors")

st.markdown("""
<div class="hero">
  <h1>Corporate Credit Risk & Financial Distress Intelligence</h1>
  <p>An industry deep dive supported by empirical evidence from the UCI Taiwanese Bankruptcy dataset.</p>
</div>
""", unsafe_allow_html=True)

def section_intro(kicker, title, description):
    st.caption(kicker.upper())
    st.header(title)
    st.write(description)

def evidence_note(text):
    st.markdown(f'<div class="note">{text}</div>', unsafe_allow_html=True)

if page == "Industry overview":
    section_intro(
        "01 · Industry landscape",
        "How the corporate credit risk industry works",
        "Corporate credit risk assessment evaluates whether a business can meet its financial obligations. "
        "It supports lending, investment, counterparty and supplier decisions. The industry combines financial "
        "information, analytical methods, expert judgement and ongoing monitoring."
    )
    a, b, c, d = st.columns(4)
    a.metric("Track A observations", "6,819")
    b.metric("Financial predictors", "95")
    c.metric("Bankrupt observations", "220")
    d.metric("Bankrupt share", "3.23%")
    st.subheader("Industry value chain")
    stages = [
        ("1. Data collection", "Financial statements, filings, payment behaviour and company disclosures"),
        ("2. Data standardisation", "Accounting definitions, period alignment, quality checks and peer context"),
        ("3. Risk assessment", "Liquidity, leverage, profitability, cash flow and debt-servicing analysis"),
        ("4. Credit decision", "Loan approval, pricing, limits, covenants and exposure decisions"),
        ("5. Ongoing monitoring", "New disclosures, deterioration signals, alerts and analyst review"),
    ]
    cols = st.columns(5)
    for col, (title, body) in zip(cols, stages):
        with col:
            st.markdown(f"**{title}**")
            st.write(body)
    st.subheader("Who participates?")
    stakeholder_data = pd.DataFrame({
        "Participant": ["Banks & lenders", "Credit rating agencies", "Credit bureaus & data providers",
                        "Investors & asset managers", "Corporate treasury & procurement"],
        "Primary role": [
            "Borrower assessment, loan pricing and portfolio monitoring",
            "Opinion on creditworthiness and relative credit risk",
            "Collect, standardise and distribute company or payment information",
            "Assess issuer risk and portfolio exposure",
            "Monitor counterparty, customer and supplier financial health",
        ],
    })
    st.dataframe(stakeholder_data, hide_index=True, use_container_width=True)
    evidence_note("Dataset context: the 3.23% bankrupt share is the prevalence in this UCI sample only. "
                  "It is not an estimate of the bankruptcy rate for Taiwan or the global corporate sector.")

elif page == "Industry demand & use cases":
    section_intro(
        "02 · Customers and demand",
        "Where credit risk intelligence is used",
        "Different users face different financial exposures. The common need is to make decisions using timely, "
        "comparable and interpretable evidence about a company's ability to meet obligations."
    )
    use_cases = pd.DataFrame({
        "User group": ["Banks and lenders", "Bond investors", "Equity investors", "Suppliers", "Corporate treasury"],
        "Decision supported": [
            "Approve, price, renew or restructure credit",
            "Assess issuer creditworthiness and downside exposure",
            "Understand balance-sheet resilience and financial deterioration",
            "Set trade credit limits and payment terms",
            "Monitor customer, supplier and counterparty concentration",
        ],
        "Useful evidence": [
            "Leverage, liquidity, interest coverage, cash flow",
            "Debt maturity, cash generation, profitability",
            "Profitability, retained earnings, debt and liquidity",
            "Working capital, payment history, leverage",
            "Cash balances, obligations, concentration and trends",
        ],
    })
    st.dataframe(use_cases, hide_index=True, use_container_width=True)
    st.subheader("Why continuous monitoring matters")
    st.write(
        "A one-time credit assessment can become stale as a company's operating performance, financing costs, "
        "working-capital needs or debt burden change. Continuous monitoring aims to detect meaningful changes "
        "when new information becomes available. It does not remove the need for analyst review."
    )
    left, right = st.columns(2)
    with left:
        st.markdown("**Traditional point-in-time assessment**")
        st.markdown("- Snapshot of reported financial statements\n- Periodic rating or review\n- Analyst-led interpretation")
    with right:
        st.markdown("**Data-enabled monitoring**")
        st.markdown("- Repeated updates as disclosures arrive\n- Trend and peer comparisons\n- Alerts linked to underlying evidence")

elif page == "Financial distress risk drivers":
    section_intro(
        "03 · Risk framework",
        "Five dimensions used to assess corporate financial health",
        "The Track A dataset includes financial predictors spanning profitability, liquidity, leverage, cash flow, "
        "efficiency, growth, interest coverage, retained earnings and equity. These map to widely used credit-risk dimensions."
    )
    drivers = [
        ("Liquidity", "Can the company meet near-term obligations?", "Current ratio · Quick ratio · Cash ratio"),
        ("Leverage", "How much debt and financial obligation does it carry?", "Debt/assets · Debt/equity · Borrowing dependency"),
        ("Debt servicing", "Can operating earnings and cash flows support financing costs?", "Interest coverage · Debt/EBITDA proxy"),
        ("Profitability", "Does the business generate sustainable returns?", "ROA · Operating margin · Net income ratios"),
        ("Cash flow", "Does accounting performance convert into cash?", "Operating cash flow · Cash flow/debt"),
    ]
    for name, question, measures in drivers:
        with st.expander(name, expanded=True):
            st.write(f"**Business question:** {question}")
            st.write(f"**Example measures:** {measures}")
    st.subheader("Evidence: association with bankruptcy in Track A")
    corr = CORRELATIONS.sort_values("Correlation")
    fig = px.bar(
        corr, x="Correlation", y="Indicator", orientation="h",
        color="Correlation", color_continuous_scale="RdBu_r",
        range_color=[-0.35, 0.35],
        title="Pearson correlation with the bankruptcy target",
    )
    fig.add_vline(x=0, line_dash="dash", line_color="gray")
    fig.update_layout(coloraxis_showscale=False, height=430, xaxis_title="Correlation", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Negative values indicate that higher indicator values are associated with the non-bankrupt class; "
               "positive values indicate association with the bankrupt class, given the target coding. "
               "These are associations, not causal effects.")

elif page == "Track A empirical evidence":
    section_intro(
        "04 · Evidence from the dataset",
        "What distinguishes bankrupt and non-bankrupt observations?",
        "This section uses results from the completed exploratory data analysis. The figures are descriptive and "
        "univariate; they are not the performance of a trained prediction model."
    )
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Observations", "6,819")
    k2.metric("Bankrupt", "220")
    k3.metric("Non-bankrupt", "6,599")
    k4.metric("Class imbalance", "≈ 30 : 1")
    st.subheader("A. Profitability: median comparison")
    med_long = MEDIANS.melt(id_vars="Indicator", var_name="Group", value_name="Median")
    fig1 = px.bar(
        med_long, x="Indicator", y="Median", color="Group", barmode="group",
        title="Median profitability indicators by target group",
        color_discrete_sequence=["#247ba0", "#e09f3e"],
    )
    fig1.update_layout(height=430, yaxis_title="Median ratio", xaxis_title="")
    st.plotly_chart(fig1, use_container_width=True)
    st.caption("ROA medians are lower in the bankrupt group. The gross-margin difference is comparatively small.")
    st.subheader("B. Effect sizes: group separation")
    eff = EFFECT_SIZES.copy()
    eff["Absolute effect size"] = eff["Cohen's d"].abs()
    fig2 = px.bar(
        eff.sort_values("Absolute effect size"), x="Absolute effect size", y="Indicator",
        orientation="h", color="Absolute effect size", color_continuous_scale="Blues",
        title="Absolute Cohen's d for selected indicators",
    )
    fig2.update_layout(height=420, coloraxis_showscale=False, xaxis_title="|Cohen's d|", yaxis_title="")
    st.plotly_chart(fig2, use_container_width=True)
    st.caption("Larger absolute effect sizes indicate stronger standardised group differences. Sign is omitted in this chart.")
    st.subheader("C. Exploratory univariate discrimination")
    auc = AUC.sort_values("Direction-adjusted univariate AUC")
    fig3 = px.bar(
        auc, x="Direction-adjusted univariate AUC", y="Indicator", orientation="h",
        title="Direction-adjusted univariate ROC-AUC separation",
        color="Direction-adjusted univariate AUC", color_continuous_scale="Teal",
    )
    fig3.update_layout(height=430, xaxis_range=[0.5, 1.0], coloraxis_showscale=False, yaxis_title="")
    st.plotly_chart(fig3, use_container_width=True)
    st.caption("These are in-sample, single-feature exploratory AUC values with direction adjusted. "
               "They are not model ROC-AUC, out-of-sample performance or a forecast of future company outcomes.")
    st.subheader("D. Key evidence table")
    st.dataframe(
        MEDIANS.merge(EFFECT_SIZES, on="Indicator", how="left"),
        hide_index=True, use_container_width=True
    )
    evidence_note("Interpretation: profitability and leverage measures show meaningful group separation in this sample. "
                  "No single ratio should be treated as a complete distress assessment.")

elif page == "Competitive landscape":
    section_intro(
        "05 · Industry structure",
        "Competitive landscape: categories of providers",
        "The industry includes established institutions and technology providers with overlapping but distinct roles. "
        "This is a category-level map, not a verified ranking of named vendors."
    )
    players = pd.DataFrame({
        "Provider category": [
            "Credit rating agencies",
            "Credit bureaus & business information providers",
            "Financial data & analytics platforms",
            "Banks' internal credit-risk teams",
            "Specialist risk analytics / monitoring platforms",
        ],
        "Typical strength": [
            "Credit opinions, rating methodologies and issuer surveillance",
            "Company profiles, payment information and business records",
            "Financial data aggregation, screening and analytical tools",
            "Relationship data, borrower information and lending expertise",
            "Automated monitoring, customised indicators and alert workflows",
        ],
        "Potential gap / differentiation opportunity": [
            "Ratings may not expose every underlying operating metric in a user's preferred format",
            "Coverage and depth of financial trajectory can vary",
            "Data availability, comparability and interpretation need validation",
            "Processes may be fragmented across systems and analyst workflows",
            "Need strong source lineage, validation and explainability",
        ],
    })
    st.dataframe(players, hide_index=True, use_container_width=True)
    st.subheader("Capability dimensions to compare in a vendor study")
    capabilities = pd.DataFrame({
        "Dimension": ["Financial data coverage", "Credit assessment", "Longitudinal monitoring",
                     "Sector-relative analysis", "Explainability / source traceability", "Workflow integration"],
        "What to investigate": [
            "Markets, company types, financial statement history and update frequency",
            "Ratings, scores, financial ratios and analyst judgement",
            "Frequency of updates, alerts and trend analysis",
            "Peer group construction and sector coverage",
            "Ability to trace an alert to source facts and formulas",
            "APIs, portfolio tools, exports and analyst workflows",
        ],
    })
    st.dataframe(capabilities, hide_index=True, use_container_width=True)
    evidence_note("For a defensible named-competitor comparison, collect current product documentation and pricing "
                  "from each provider. Do not infer product capabilities from company names alone.")

elif page == "Opportunities & limitations":
    section_intro(
        "06 · Strategic outlook",
        "Industry opportunities, challenges and research boundaries",
        "The evidence supports the relevance of multidimensional financial analysis. It does not, by itself, prove "
        "that a particular platform can predict bankruptcy early or outperform established providers."
    )
    left, right = st.columns(2)
    with left:
        st.subheader("Potential opportunities")
        st.markdown(
            "- Continuous monitoring of financial deterioration\n"
            "- Explainable alerts linked to reported financial facts\n"
            "- Combining liquidity, leverage, profitability and cash-flow signals\n"
            "- Sector-aware benchmarking where peer coverage is adequate\n"
            "- Analyst workflows that surface evidence rather than opaque scores"
        )
    with right:
        st.subheader("Industry challenges")
        st.markdown(
            "- Delayed and incomplete financial disclosures\n"
            "- Accounting and taxonomy differences\n"
            "- False positives and changing business models\n"
            "- Imbalanced distress outcomes\n"
            "- Need for independent outcome labels and point-in-time testing"
        )
    st.subheader("Track A: methodology and limitations")
    limitations = [
        ("Historical scope", "Source period 1999–2009; not a current market snapshot."),
        ("No usable sector labels", "The released CSV does not support sector-level bankruptcy-rate comparisons."),
        ("No usable time sequence", "Cannot validate warning lead time or deterioration trajectories."),
        ("Class imbalance", "220 bankrupt vs 6,599 non-bankrupt observations; evaluation must account for imbalance."),
        ("Extreme ratios", "Some ratios are highly skewed or unstable due to very small denominators."),
        ("No causal inference", "Correlations and group differences do not prove that a ratio causes bankruptcy."),
        ("No direct transfer to SEC firms", "Track A probabilities must not be applied to Track B companies."),
    ]
    st.dataframe(pd.DataFrame(limitations, columns=["Limitation", "Implication"]), hide_index=True, use_container_width=True)
    st.subheader("Recommended research next steps")
    st.markdown(
        "1. Validate financial indicator definitions and data quality.\n"
        "2. Build a class-imbalance-aware benchmark model using stratified evaluation.\n"
        "3. Report bankrupt-class precision, recall, F1 and PR-AUC, alongside ROC-AUC.\n"
        "4. Use explainability to examine which indicators drive model outputs.\n"
        "5. Keep the Track A benchmark separate from the SEC longitudinal Track B workstream."
    )
    st.markdown(
        "**Dataset source:** [UCI Machine Learning Repository — Taiwanese Bankruptcy Prediction]"
        "(https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction)"
    )

st.divider()
st.caption(
    "AEGIS Industry Deep Dive · Track A evidence is drawn from the completed EDA notebook. "
    "Industry descriptions are a research framework, not measured market-size estimates. "
    "This dashboard is for educational research and is not a credit rating or investment recommendation."
)
