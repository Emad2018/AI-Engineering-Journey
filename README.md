# AI-Engineering-Journey

My Personal AI/ML Learning University: a progressive knowledge base from Python fundamentals to production AI systems.

## Learning objectives

- Understand why each technique exists and its mathematical foundations.
- Know its advantages, limitations and when to use it.
- Compare alternatives with reproducible evidence.
- Apply it to real-world problems with modular, reusable, tested code.

## Curriculum

1. [Python](01_Python/README.md)
2. [Mathematics](02_Mathematics/README.md)
3. [Data Analysis](03_Data_Analysis/README.md)
4. [Machine Learning](04_Machine_Learning/README.md)
5. [Deep Learning](05_Deep_Learning/README.md)
6. [Generative AI and LLMs](06_Generative_AI/README.md)
7. [AI Agents](07_AI_Agents/README.md)
8. [MLOps](08_MLOps/README.md)

Study notes live in [`notes/`](notes/README.md).

## Documentation

- [Learning roadmap](LEARNING_ROADMAP.md)
- [Learning progress](LEARNING_PROGRESS.md)
- [Notebook standards](.github/skills/ml-learning-mentor/references/notebook-template.md)
- [Coding standards](CODING_STANDARDS.md)
- [Model comparison standards](.github/skills/ml-learning-mentor/references/model-comparison-standards.md)
- [Dataset catalog](DATASET_CATALOG.md)
- [References](REFERENCES.md)

## Projects

See the [project index](projects/README.md).

## Labs and shared pipeline

Model notebooks are hands-on labs built on the [`ml_lab`](ml_lab/) package. Start with [Logistic Regression](04_Machine_Learning/02_Supervised_Learning/02_Classification/01_Logistic_Regression.ipynb). Run tests with `pytest`.

## Python environment

Python 3.11 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

Install heavier libraries (PyTorch, TensorFlow, Transformers, LangChain, MLflow, FastAPI) when a module needs them.

## Adding learning material

1. Name notebooks `NN_Topic_Name.ipynb`.
2. Start from the [notebook template](.github/skills/ml-learning-mentor/templates/notebook-template.md) and follow the standards above.
3. Update [learning progress](LEARNING_PROGRESS.md).

With GitHub Copilot, ask it to use the [`ml-learning-mentor` skill](.github/skills/ml-learning-mentor/SKILL.md). A folder is enough; it discovers the topics itself:

```text
Use the /ml-learning-mentor skill. Discover and develop the entire 04_Machine_Learning/ folder.
```
