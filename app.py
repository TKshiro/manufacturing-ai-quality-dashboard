from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from src.analysis import calculate_summary, defect_pareto, detect_risk_flags, line_performance
from src.report import build_markdown_report
st.set_page_config(page_title='Manufacturing AI Quality Dashboard',layout='wide')
st.title('Manufacturing AI Quality Dashboard'); st.caption('Reproducible synthetic data · Quality KPIs · Defect Pareto · Risk flags')
default=Path(__file__).parent/'data/sample_inspection_data.csv'; uploaded=st.sidebar.file_uploader('Upload inspection CSV',type=['csv'])
try: df=pd.read_csv(uploaded) if uploaded is not None else pd.read_csv(default)
except Exception as exc: st.error(str(exc)); st.stop()
lines=st.sidebar.multiselect('Production lines',sorted(df['line'].unique()),default=sorted(df['line'].unique())); filtered=df[df['line'].isin(lines)].copy()
if filtered.empty: st.warning('No rows match the filter.'); st.stop()
s=calculate_summary(filtered); c1,c2,c3,c4=st.columns(4); c1.metric('Inspections',f'{s.total:,}'); c2.metric('Pass rate',f'{s.pass_rate:.1%}'); c3.metric('Defect rate',f'{s.defect_rate:.1%}'); c4.metric('Avg cycle time',f'{s.avg_cycle_time_sec:.2f} sec')
st.subheader('Line Performance'); perf=line_performance(filtered); st.dataframe(perf.style.format({'defect_rate':'{:.1%}','avg_cycle_time_sec':'{:.2f}','avg_temperature_c':'{:.2f}','avg_vibration_mm_s':'{:.2f}'}),use_container_width=True)
left,right=st.columns(2)
with left:
    st.subheader('Defect Pareto'); p=defect_pareto(filtered)
    if p.empty: st.info('No defects.')
    else:
        fig,ax=plt.subplots(); ax.bar(p['defect_type'],p['count']); ax.set_ylabel('Cases'); ax.tick_params(axis='x',rotation=35); fig.tight_layout(); st.pyplot(fig)
with right:
    st.subheader('Risk Flags'); flags=detect_risk_flags(filtered)
    if flags:
        for f in flags: st.warning(f)
    else: st.success('No configured thresholds were breached.')
report=build_markdown_report(filtered); st.download_button('Download Markdown Report',report.encode('utf-8'),'quality_report.md','text/markdown')
with st.expander('Data Disclosure'): st.write('The bundled dataset is synthetic and reproducible with seed 42. This is a workflow demo, not a deployed factory AI system.')
