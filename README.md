# Manufacturing AI Quality Dashboard

A portfolio-ready Python project for visualizing manufacturing inspection data,
identifying defect concentration, and generating a reproducible quality report.

> 日本語概要：製造現場の検査データを可視化し、不良率、工程別リスク、
> 不良パレート、改善アクションを整理するStreamlitデモです。

## Highlights

- deterministic synthetic-data generation
- data validation and KPI calculation
- defect Pareto and line-risk analysis
- downloadable Markdown report
- automated tests and GitHub Actions

## Important disclosure

The bundled inspection data is **synthetic** and reproducible with seed `42`.
This repository does not claim a real factory deployment or production-grade vision model.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Regenerate data

```bash
python -m src.data_generator --rows 1200 --seed 42
```

## Tests

```bash
pytest -q
```

## Portfolio talking points

- Converted manufacturing inspection records into operational KPIs.
- Designed reproducible demo data instead of presenting unverifiable claims.
- Added tests and CI for recruiter-friendly review.

## Roadmap

- MVTec AD image anomaly model integration
- product-specific thresholds
- Japanese/English report generation

## License
MIT
