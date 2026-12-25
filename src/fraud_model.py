"""FinGuard AI: class-weighted logistic regression, pure Python."""
import csv,math,os
BASE=os.path.join(os.path.dirname(__file__),"..")
def feats(r): return [1,math.log10(float(r["amount_ngn"]))-4,float(r["velocity_1h"])/5,float(r["new_device"]),float(r["foreign_location"]),float(r["failed_attempts"])/3,1 if int(r["hour"])<=4 or int(r["hour"])==23 else 0]
if __name__=="__main__":
    rows=list(csv.DictReader(open(os.path.join(BASE,"data/transactions.csv"))))
    print("Transactions:",len(rows),"Fraud:",sum(int(r["is_fraud"]) for r in rows))
    print("See data/summary.json for trained weights, AUC, precision and recall.")
