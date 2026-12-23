import argparse,json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save(output):
    plt.tight_layout(); plt.savefig(output/"analysis.png",dpi=150); plt.close()
def analyze(d):
    r=d[['EmpID','Attrition']].copy()
    if r.EmpID.isna().any() or not r.Attrition.isin(['Yes','No']).all(): raise ValueError('missing employee ID or invalid status')
    if (r.groupby('EmpID').Attrition.nunique()>1).any(): raise ValueError('conflicting status')
    u=r.drop_duplicates('EmpID'); left=int((u.Attrition=='Yes').sum())
    return {'raw_rows':len(r),'unique_employees':len(u),'duplicate_id_rows':len(r)-len(u),'raw_attrition_yes':int((r.Attrition=='Yes').sum()),'unique_attrition_yes':left,'employee_attrition_rate_pct':round(100*left/len(u),4),'employee_status_counts':u.Attrition.value_counts().to_dict()}
def plot(s,output):
    pd.Series(s['employee_status_counts']).plot.bar(color=['#287b8e','#d59451'],title='Distinct employee status')
    plt.ylabel('Unique employees'); plt.xticks(rotation=0); save(output)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--input",default="data/HR_Analytics.csv");p.add_argument("--output",default="outputs");a=p.parse_args()
    out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    result=analyze(pd.read_csv(a.input))
    (out/"summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    plot(result,out)
    print(json.dumps(result,indent=2))
