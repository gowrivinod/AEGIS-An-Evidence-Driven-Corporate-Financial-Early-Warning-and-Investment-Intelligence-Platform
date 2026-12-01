import requests, json, time
HEADERS = {"User-Agent": "mb26008@students.iitmandi.ac.in"}
TICKERS = ["MSFT","ORCL","CSCO","IBM","WMT","COST","KO","PEP","CAT","DE","HON","UPS",
           "JNJ","ABT","MDT","PFE","XOM","CVX","COP","SLB","HD","MCD","NKE","LOW"]

m = requests.get("https://www.sec.gov/files/company_tickers.json", headers=HEADERS).json()
cik = {v["ticker"]: str(v["cik_str"]).zfill(10) for v in m.values()}

for t in TICKERS:
    r = requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik[t]}.json", headers=HEADERS)
    json.dump(r.json(), open(f"data/raw/{t}.json", "w"))
    print(t, r.status_code); time.sleep(0.2)   # stay under SEC rate limits