import pandas as pd, numpy as np, os
from sklearn.ensemble import IsolationForest, HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import average_precision_score, roc_auc_score

p = pd.read_csv("data/processed/features.csv", parse_dates=["end","available_date"]).sort_values("available_date")
BASE = ["current_ratio","cash_ratio","debt_to_assets","debt_to_equity","int_coverage","cfo_to_debt","roa","op_margin"]
X_COLS = BASE + [c + "_chg" for c in BASE] + ["rev_growth"]
p["log_assets"] = np.log(p.assets.where(p.assets > 0)); X_COLS.append("log_assets")

# --- Anomaly (M2): train on the earliest 70% of dates, apply to all ---
cut = p.available_date.quantile(.70)
imp = SimpleImputer(strategy="median").fit(p.loc[p.available_date <= cut, BASE])
iso = IsolationForest(n_estimators=300, random_state=42).fit(imp.transform(p.loc[p.available_date <= cut, BASE]))
p["A_raw"] = -iso.score_samples(imp.transform(p[BASE]))
p["A"] = p.groupby("end").A_raw.rank(pct=True) * 100
p["hybrid_index"] = 0.7 * p["F"] + 0.2 * p["T"].fillna(0) + 0.1 * p["A"]

# --- Supervised (M1): distress within 4 quarters ---
p["ml_prob"] = np.nan
if os.path.exists("data/events.csv") and os.path.getsize("data/events.csv") > 60:
    ev = pd.read_csv("data/events.csv", parse_dates=["event_date"]).groupby("ticker").event_date.min()
    p["event_date"] = p.ticker.map(ev)
    p["label"] = ((p.event_date > p.available_date) & (p.event_date <= p.available_date + pd.Timedelta(days=365))).astype(int)
    p = p[~(p.event_date <= p.available_date)]                      # censor post-event rows
    tr = p[p.available_date <= p.available_date.quantile(.6)]
    va = p[(p.available_date > tr.available_date.max()) & (p.available_date <= p.available_date.quantile(.8))]
    te = p[p.available_date > va.available_date.max()]
    models = {
      "logit": make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                             LogisticRegression(C=0.5, class_weight="balanced", max_iter=1000)),
      "gbm": HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=300,
                                            class_weight="balanced", random_state=42)}
    for n, m in models.items():
        m.fit(tr[X_COLS], tr.label)
        if te.label.sum() > 0:
            s = m.predict_proba(te[X_COLS])[:, 1]
            print(n, "PR-AUC", round(average_precision_score(te.label, s), 3), "ROC-AUC", round(roc_auc_score(te.label, s), 3))
    p["ml_prob"] = models["gbm"].predict_proba(p[X_COLS])[:, 1]
else:
    print("No events.csv content: supervised model skipped; scoring with rule index + anomaly only.")

p["risk_band"] = pd.cut(p.hybrid_index, [-1, 24, 49, 74, 100], labels=["Lower","Moderate","Elevated","High"])
p.to_csv("data/processed/scored.csv", index=False)