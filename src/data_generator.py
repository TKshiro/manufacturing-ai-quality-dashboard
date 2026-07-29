from __future__ import annotations
import argparse, random
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd

DEFECT_TYPES=["scratch","dent","color_variation","dimension_error","contamination"]
LINES=["Line-A","Line-B","Line-C","Line-D"]
PRODUCTS=["MX-100","MX-200","MX-300"]

def generate_inspection_data(rows:int=1200, seed:int=42, start:str="2026-04-01 08:00:00") -> pd.DataFrame:
    """Generate deterministic synthetic inspection records."""
    if rows <= 0: raise ValueError("rows must be greater than 0")
    rng=random.Random(seed); start_dt=datetime.fromisoformat(start); records=[]
    line_risk={"Line-A":0.025,"Line-B":0.045,"Line-C":0.075,"Line-D":0.035}
    weights={"Line-A":[.30,.20,.20,.15,.15],"Line-B":[.20,.30,.15,.20,.15],"Line-C":[.16,.16,.18,.32,.18],"Line-D":[.20,.15,.30,.15,.20]}
    for i in range(rows):
        line=rng.choice(LINES); product=rng.choice(PRODUCTS); ts=start_dt+timedelta(minutes=3*i)
        shift=.025 if i>=int(rows*.65) and line=="Line-C" else 0.0
        is_defect=rng.random()<min(line_risk[line]+shift,.30)
        defect=rng.choices(DEFECT_TYPES,weights=weights[line],k=1)[0] if is_defect else "none"
        temp=rng.gauss(68,2); vib=max(.2,rng.gauss(2.4,.45)); cycle=max(18,rng.gauss(31,2.8))
        if is_defect:
            temp+=rng.uniform(1,4); vib+=rng.uniform(.2,1.1); cycle+=rng.uniform(.5,3.5)
        records.append({"timestamp":ts.isoformat(sep=" "),"line":line,"product":product,"lot_id":f"LOT-{ts:%Y%m%d}-{i//50+1:03d}","result":"NG" if is_defect else "OK","defect_type":defect,"cycle_time_sec":round(cycle,2),"temperature_c":round(temp,2),"vibration_mm_s":round(vib,2)})
    return pd.DataFrame(records)

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--rows',type=int,default=1200); parser.add_argument('--seed',type=int,default=42); parser.add_argument('--output',type=Path,default=Path('data/sample_inspection_data.csv')); args=parser.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True); df=generate_inspection_data(args.rows,args.seed); df.to_csv(args.output,index=False); print(f"Wrote {len(df):,} rows to {args.output}")
if __name__=='__main__': main()
