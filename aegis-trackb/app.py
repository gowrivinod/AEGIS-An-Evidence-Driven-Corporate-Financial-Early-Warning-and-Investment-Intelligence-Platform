import streamlit as st, pandas as pd, plotly.express as px

st.set_page_config(page_title="AEGIS Track B", layout="wide")
df = pd.read_csv("data/processed/scored.csv", parse_dates=["end","available_date"])

st.title("AEGIS Track B: SEC Financial Risk Monitor")
st.caption("Research signals from SEC filings. Not a credit rating, default probability or investment advice.")

sectors = {"Technology":["MSFT","ORCL","CSCO","IBM"],"Staples":["WMT","COST","KO","PEP"],
           "Industrials":["CAT","DE","HON","UPS"],"Healthcare":["JNJ","ABT","MDT","PFE"],
           "Energy":["XOM","CVX","COP","SLB"],"Discretionary":["HD","MCD","NKE","LOW"]}
tick = st.sidebar.selectbox("Company", sorted(df.ticker.unique()))
d = df[df.ticker == tick].sort_values("end")
last = d.dropna(subset=["hybrid_index"]).tail(1)

tab1, tab2, tab3 = st.tabs(["Company", "Universe", "Evidence"])
with tab1:
    if last.empty: st.warning("Not enough data for a score (coverage below 80% or debt servicing missing).")
    else:
        r = last.iloc[0]
        c = st.columns(5)
        c[0].metric("Hybrid Index", f"{r['hybrid_index']:.0f}", r['risk_band'])
        c[1].metric("Fundamental F", f"{r['F']:.0f}")
        c[2].metric("Trajectory T", f"{r['T']:.0f}")
        c[3].metric("Anomaly A", f"{r['A']:.0f}")
        c[4].metric("ML Probability","n/a" if pd.isna(r['ml_prob']) else f"{r['ml_prob']:.1%}")
    st.plotly_chart(px.line(d, x="end", y=["hybrid_index","F","T","A"], title="Risk over time"), use_container_width=True)
    m = st.multiselect("Ratios", ["current_ratio","debt_to_assets","int_coverage","cfo_to_debt","roa","op_margin"],
                       default=["current_ratio","int_coverage"])
    if m: st.plotly_chart(px.line(d, x="end", y=m), use_container_width=True)
with tab2:
    latest = df.sort_values("end").groupby("ticker").tail(1).sort_values("hybrid_index", ascending=False)
    st.dataframe(latest[["ticker","end","available_date","hybrid_index","risk_band","ml_prob","coverage"]], use_container_width=True)
    st.plotly_chart(px.bar(latest, x="ticker", y="hybrid_index", color="risk_band"), use_container_width=True)
with tab3:
    st.write("Source facts behind the latest score (formula inputs, filing availability date):")
    st.dataframe(d.tail(8)[["end","available_date","assets","liab","debt_proxy","equity","op_income","interest","cfo","current_ratio","int_coverage"]])
    st.caption("Debt is a reported debt proxy (current plus non-current long-term debt); leases are not yet included.")