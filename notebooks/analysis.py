import csv,os
from collections import defaultdict
BASE=os.path.join(os.path.dirname(__file__),"..")
rows=list(csv.DictReader(open(os.path.join(BASE,"data/transactions_scored.csv"))))
print(len(rows),"transactions,",sum(int(r["is_fraud"]) for r in rows),"fraud")
for k in ["channel","risk_band"]:
    g=defaultdict(list)
    for r in rows:g[r[k]].append(r)
    print(k,{kk:round(100*sum(int(x["is_fraud"]) for x in v)/len(v),2) for kk,v in g.items()})
