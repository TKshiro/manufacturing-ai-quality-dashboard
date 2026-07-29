import pandas as pd, pytest
from src.analysis import calculate_summary, defect_pareto, detect_risk_flags
from src.data_generator import generate_inspection_data

def test_generation_is_reproducible(): pd.testing.assert_frame_equal(generate_inspection_data(25,7),generate_inspection_data(25,7))
def test_summary_is_consistent():
    s=calculate_summary(generate_inspection_data(100,42)); assert s.total==100; assert s.ok+s.ng==100; assert s.pass_rate+s.defect_rate==pytest.approx(1)
def test_pareto_cumulative_share():
    p=defect_pareto(generate_inspection_data(500,42));
    if not p.empty: assert p['cumulative_share'].iloc[-1]==pytest.approx(1)
def test_flags_list(): assert isinstance(detect_risk_flags(generate_inspection_data(100,42)),list)
