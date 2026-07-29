from __future__ import annotations
from dataclasses import dataclass
import pandas as pd
REQUIRED_COLUMNS={"timestamp","line","product","lot_id","result","defect_type","cycle_time_sec","temperature_c","vibration_mm_s"}
@dataclass(frozen=True)
class QualitySummary:
    total:int; ok:int; ng:int; pass_rate:float; defect_rate:float; avg_cycle_time_sec:float

def validate_data(df):
    missing=REQUIRED_COLUMNS.difference(df.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df.empty: raise ValueError("Dataset is empty")
    invalid=set(df['result'].dropna().unique()).difference({'OK','NG'})
    if invalid: raise ValueError(f"Unexpected result values: {sorted(invalid)}")

def prepare_data(df):
    validate_data(df); x=df.copy(); x['timestamp']=pd.to_datetime(x['timestamp'],errors='raise')
    for c in ['cycle_time_sec','temperature_c','vibration_mm_s']: x[c]=pd.to_numeric(x[c],errors='raise')
    return x

def calculate_summary(df):
    x=prepare_data(df); total=len(x); ok=int((x['result']=='OK').sum()); ng=total-ok
    return QualitySummary(total,ok,ng,ok/total,ng/total,float(x['cycle_time_sec'].mean()))

def defect_pareto(df):
    x=prepare_data(df); d=x.loc[x['result']=='NG','defect_type']
    if d.empty: return pd.DataFrame(columns=['defect_type','count','share','cumulative_share'])
    r=d.value_counts().rename_axis('defect_type').reset_index(name='count'); r['share']=r['count']/r['count'].sum(); r['cumulative_share']=r['share'].cumsum(); return r

def line_performance(df):
    x=prepare_data(df); r=(x.assign(is_ng=(x['result']=='NG').astype(int)).groupby('line',as_index=False).agg(inspections=('result','size'),ng_count=('is_ng','sum'),avg_cycle_time_sec=('cycle_time_sec','mean'),avg_temperature_c=('temperature_c','mean'),avg_vibration_mm_s=('vibration_mm_s','mean')))
    r['defect_rate']=r['ng_count']/r['inspections']; return r.sort_values('defect_rate',ascending=False).reset_index(drop=True)

def detect_risk_flags(df, defect_rate_threshold=.06, vibration_threshold=3.0):
    flags=[]
    for row in line_performance(df).itertuples(index=False):
        reasons=[]
        if row.defect_rate>=defect_rate_threshold: reasons.append(f"defect rate {row.defect_rate:.1%}")
        if row.avg_vibration_mm_s>=vibration_threshold: reasons.append(f"average vibration {row.avg_vibration_mm_s:.2f} mm/s")
        if reasons: flags.append(f"{row.line}: "+', '.join(reasons))
    return flags
