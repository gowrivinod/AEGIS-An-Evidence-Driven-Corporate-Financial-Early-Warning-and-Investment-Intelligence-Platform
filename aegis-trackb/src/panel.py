import json, pandas as pd, numpy as np
from ingest import TICKERS  # or paste the list

FLOW = {"revenue": ["RevenueFromContractWithCustomerExcludingAssessedTax","Revenues","SalesRevenueNet"],
        "op_income": ["OperatingIncomeLoss"], "interest": ["InterestExpense","InterestExpenseDebt"],
        "net_income": ["NetIncomeLoss"], "cfo": ["NetCashProvidedByUsedInOperatingActivities"]}
INST = {"cur_assets": ["AssetsCurrent"], "cur_liab": ["LiabilitiesCurrent"], "assets": ["Assets"],
        "liab": ["Liabilities"], "equity": ["StockholdersEquity"],
        "debt_nc": ["LongTermDebtNoncurrent","LongTermDebt"], "debt_c": ["LongTermDebtCurrent","DebtCurrent"],
        "cash": ["CashAndCashEquivalentsAtCarryingValue"]}

def raw_rows(t):
    g = json.load(open(f"data/raw/{t}.json"))["facts"]["us-gaap"]; rows = []
    for item, tags in {**FLOW, **INST}.items():
        for rank, tag in enumerate(tags):
            for f in g.get(tag, {}).get("units", {}).get("USD", []):
                if f["form"] in ("10-K","10-Q"):
                    rows.append(dict(item=item, rank=rank, start=f.get("start"), end=f["end"],
                                     val=f["val"], filed=f["filed"], accn=f["accn"]))
    d = pd.DataFrame(rows)
    d = d.sort_values(["item","end","start","rank","filed"]).drop_duplicates(["item","end","start"])
    return d

def flows(d):
    d = d[d.item.isin(FLOW)].copy()
    d["start"], d["end"] = pd.to_datetime(d.start), pd.to_datetime(d.end)
    d["days"] = (d.end - d.start).dt.days
    d = d[d.days.between(80, 380)]
    out = []
    for (item, start), g in d.groupby(["item","start"]):
        g = g.sort_values("end").copy()
        g["q"] = g.val.diff()
        if g.days.iloc[0] <= 110: g.iloc[0, g.columns.get_loc("q")] = g.val.iloc[0]
        out.append(g.dropna(subset=["q"])[["item","end","q","filed"]].rename(columns={"q":"val"}))
    return pd.concat(out)

def build(t):
    d = raw_rows(t)
    f = flows(d)
    i = d[d.item.isin(INST)].copy(); i["end"] = pd.to_datetime(i.end)
    both = pd.concat([f, i[["item","end","val","filed"]]]).sort_values("filed").drop_duplicates(["item","end"])
    p = both.pivot(index="end", columns="item", values="val")
    p["available_date"] = pd.to_datetime(both.groupby("end").filed.max())
    p["ticker"] = t
    return p.reset_index()

panel = pd.concat([build(t) for t in TICKERS], ignore_index=True)
panel["debt_proxy"] = panel[["debt_nc","debt_c"]].sum(axis=1, min_count=1)   # label as "reported debt proxy"
panel.to_csv("data/processed/panel.csv", index=False)
print(panel.groupby("ticker").size())