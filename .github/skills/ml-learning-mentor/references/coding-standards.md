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

## Layout for code that outgrows a notebook

Move code into modules when more than one notebook uses it.

Create only the files a topic actually needs.

```text
topic/
    README.md
    notebooks/
    src/
        __init__.py
        data_loader.py
        preprocessing.py
        models.py
        evaluation.py
        visualization.py
        utils.py
    tests/
    requirements.txt
```
