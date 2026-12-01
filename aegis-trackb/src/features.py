import pandas as pd, numpy as np
p = pd.read_csv("data/processed/panel.csv", parse_dates=["end","available_date"]).sort_values(["ticker","end"])

def div(a, b): return (a / b.where(b.abs() > 0))

p["current_ratio"]  = div(p.cur_assets, p.cur_liab)
p["cash_ratio"]     = div(p.cash, p.cur_liab)
p["debt_to_assets"] = div(p.debt_proxy, p.assets)
p["debt_to_equity"] = div(p.debt_proxy, p.equity.where(p.equity > 0))
p["int_coverage"]   = div(p.op_income, p.interest)
p["cfo_to_debt"]    = div(p.cfo * 4, p.debt_proxy)        # annualised quarterly CFO
p["roa"]            = div(p.net_income * 4, p.assets)
p["op_margin"]      = div(p.op_income, p.revenue)

# year-over-year change: match nearest period ~1 year earlier (within 45 days)
BASE = ["current_ratio","cash_ratio","debt_to_assets","debt_to_equity","int_coverage","cfo_to_debt","roa","op_margin"]
prior = p[["ticker","end"] + BASE + ["revenue"]].copy(); prior["end"] += pd.Timedelta(days=365)
prior.columns = ["ticker","end"] + [c + "_py" for c in BASE] + ["revenue_py"]
p = p.sort_values("end"); prior = prior.sort_values("end")
p = pd.merge_asof(p, prior, on="end", by="ticker", tolerance=pd.Timedelta(days=45), direction="nearest")
p["rev_growth"] = p.revenue / p.revenue_py - 1
for c in BASE: p[c + "_chg"] = p[c] - p[c + "_py"]

# 0-100 risk percentiles per period (higher = worse)
HIGHER_IS_BETTER = ["current_ratio","cash_ratio","int_coverage","cfo_to_debt","roa","op_margin","rev_growth"]
HIGHER_IS_WORSE  = ["debt_to_assets","debt_to_equity"]
for c in HIGHER_IS_BETTER: p["r_" + c] = 100 - p.groupby("end")[c].rank(pct=True) * 100
for c in HIGHER_IS_WORSE:  p["r_" + c] = p.groupby("end")[c].rank(pct=True) * 100

dims = {"liq": (["r_current_ratio","r_cash_ratio"], .20), "lev": (["r_debt_to_assets","r_debt_to_equity"], .20),
        "ds":  (["r_int_coverage","r_cfo_to_debt"], .30), "prof": (["r_roa","r_op_margin","r_rev_growth"], .15)}
w_used, F = 0, 0
for k, (cols, w) in dims.items():
    p["d_" + k] = p[cols].mean(axis=1)
    F = F + p["d_" + k].fillna(0) * w; w_used = w_used + p["d_" + k].notna() * w
p["F"] = F / w_used.replace(0, np.nan)
p["coverage"] = w_used / sum(w for _, w in dims.values())
p.loc[(p.coverage < .8) | p.d_ds.isna(), "F"] = np.nan   # blueprint coverage rule

# trajectory vs prior year
# trajectory vs prior year
p = p.sort_values(["ticker", "end"])
p["F_py"] = p.groupby("ticker")["F"].shift(4)   # shortcut; see note below
traj = (p["F"] - p["F_py"]).clip(lower=0)
p["T"] = (traj / traj.quantile(.95) * 100).clip(0, 100)
p.to_csv("data/processed/features.csv", index=False)