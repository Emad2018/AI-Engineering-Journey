# Python Coding Standards

- Python 3, PEP 8, meaningful names.
- Modular code with separation of concerns.
- Type hints and docstrings.
- Reusable functions; classes only when they hold state or behaviour worth grouping.
- Unit tests, including edge cases.
- Reproducible experiments: fixed seeds, recorded versions and data sources.
- Proper error handling: catch specific exceptions, fail loudly.
- Clear configuration: no magic numbers, hard-coded paths or secrets.
- NumPy and Pandas for data, scikit-learn for classical ML, PyTorch for deep learning.
- Use virtual environments. Avoid unnecessary abstractions and dependencies.
- Explain the implementation and important design decisions.

## Educational and professional implementations

- Educational: from scratch, readable, one idea at a time. Say that it is not for production.
- Professional: library-based, with pipelines, validation and error handling.
- Where both exist, check that they agree on the same data and explain any differences.

## Shared pipeline

Classification labs share one package at the repository root, installed by `pip install -r requirements.txt`:

| Module | Functions |
|---|---|
| `ml_lab/data.py` | `make_sensor_fault_data`, `load_csv`, `quality_report`, `clean`, `split` |
| `ml_lab/model.py` | `build_pipeline`, `coefficients` |
| `ml_lab/evaluate.py` | `cross_validate_model`, `score_on_test` |
| `ml_lab/plots.py` | `class_balance`, `feature_by_class`, `correlations`, `evaluation_report` |

- Reuse these; a new model normally changes only the estimator passed to `build_pipeline`.
- Add a function only when a lab needs it, with a test in `tests/`.
- Regression, clustering and time-series labs need other splits and metrics. Add those to `ml_lab` with the first lab that needs them; do not force them into the classification functions.
- Keep topic-specific code (one experiment, one chart) in the notebook.
