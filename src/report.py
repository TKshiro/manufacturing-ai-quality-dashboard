from datetime import datetime
from .analysis import calculate_summary, defect_pareto, detect_risk_flags, line_performance

def build_markdown_report(df):
    s=calculate_summary(df); p=defect_pareto(df); l=line_performance(df); flags=detect_risk_flags(df)
    top='No defects' if p.empty else f"{p.iloc[0]['defect_type']} ({int(p.iloc[0]['count'])} cases, {p.iloc[0]['share']:.1%})"
    worst=l.iloc[0]; flag_text='\n'.join(f'- {x}' for x in flags) if flags else '- No threshold breaches'
    return f"""# Manufacturing Quality Analysis Report\n\nGenerated: {datetime.now():%Y-%m-%d %H:%M}\n\n## Executive Summary\n\n- Total inspections: **{s.total:,}**\n- Pass rate: **{s.pass_rate:.1%}**\n- Defect rate: **{s.defect_rate:.1%}**\n- Average cycle time: **{s.avg_cycle_time_sec:.2f} sec**\n- Top defect: **{top}**\n- Highest-risk line: **{worst['line']} ({worst['defect_rate']:.1%} defect rate)**\n\n## Risk Flags\n\n{flag_text}\n\n## Recommended Next Actions\n\n1. Review the process conditions of the highest-risk line.\n2. Check concentration by product, lot, and time window.\n3. Verify sensor calibration before treating correlation as causation.\n4. Run a controlled trial after corrective action.\n\n## Data Disclosure\n\nThis report uses synthetic demonstration data and is not evidence of a real factory deployment.\n"""
