"""Generate the scaffold. Only creates new files; existing files are skipped."""

import hashlib
import json
import sys
from pathlib import Path

from curriculum import AREAS

ROOT = Path(sys.argv[1])

SECTIONS = [
    "Learning Objectives", "Prerequisites", "Introduction", "Conceptual Understanding",
    "Mathematical Foundations", "How It Works", "Algorithms and Models",
    "Python Implementation", "Practical Examples", "Visualization", "Model Evaluation",
    "Advantages and Limitations", "Comparisons with Alternatives", "Real-World Use Cases",
    "Exercises", "Knowledge Check", "Summary", "References",
]
CRITERIA = [
    "Mathematical foundations", "Core algorithm", "Advantages", "Limitations", "Assumptions",
    "Hyperparameters", "Computational complexity", "Interpretability", "Scalability",
    "Data requirements", "Real-world use cases",
]
CODE_SECTIONS = {"Python Implementation", "Practical Examples", "Visualization", "Model Evaluation"}
ACRONYMS = {"Tf": "tf", "VLLM": "vLLM", "t": "t"}
TITLE_OVERRIDES = {
    "t_SNE": "t-SNE", "CSV_JSON_and_YAML": "CSV, JSON and YAML", "AB_Testing": "A/B Testing",
    "CI_CD_Fundamentals": "CI/CD Fundamentals", "Llama_Cpp": "llama.cpp",
    "Ollama_and_Llama_Cpp": "Ollama and llama.cpp", "K_Means": "K-Means",
    "FP_Growth": "FP-Growth", "Data_Pipelines_with_Tf_Data": "Data Pipelines with tf.data",
    "VLLM_and_Serving_Engines": "vLLM and Serving Engines", "LSTM_GRU": "LSTM and GRU",
    "CI_CD_for_ML": "CI/CD for ML", "TensorFlow_Keras": "TensorFlow and Keras",
    "PEFT_LoRA_QLoRA": "PEFT, LoRA and QLoRA",
}
EXISTING = {
    "01_Python": [("Exception Handling practice notebook", "exception_handling_notebook.ipynb")],
    "03_Data_Analysis": [("Introductory notes", "intro.ipynb")],
}


def title(name: str) -> str:
    stem = name.split("_", 1)[1] if name[:2].isdigit() else name
    return TITLE_OVERRIDES.get(stem, stem.replace("_", " "))


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        print(f"SKIP existing {path}")
        return
    path.write_text(text.rstrip("\n") + "\n", encoding="utf-8")


def notebook(name: str, topic: str, area: str, prereq: str, path_key: str) -> str:
    heading = title(name)
    cells = []

    def add(kind: str, source: str) -> None:
        cell = {
            "cell_type": kind,
            "id": hashlib.sha1(f"{path_key}:{len(cells)}".encode()).hexdigest()[:8],
            "metadata": {},
            "source": source.splitlines(keepends=True),
        }
        if kind == "code":
            cell.update(execution_count=None, outputs=[])
        cells.append(cell)

    toc = "\n".join(f"{i}. [{s}](#{i}.-{s.replace(' ', '-')})" for i, s in enumerate(SECTIONS, 1))
    add("markdown", f"# {heading}\n\n**Area:** {area} · **Module:** {topic}\n\n"
                    f"A learning guide to {heading}, from fundamentals to advanced use.\n\n"
                    f"## Table of Contents\n\n{toc}")
    bodies = {
        "Learning Objectives": f"- [ ] TODO: Explain what {heading} is and why it exists.\n- [ ] TODO: Describe how it works and when to use it.\n- [ ] TODO: Implement and evaluate it in Python.",
        "Prerequisites": f"- {prereq}\n- TODO: Add topic-specific prerequisites.",
        "Introduction": f"TODO: Introduce {heading} and the problem it solves.",
        "Conceptual Understanding": "TODO: Intuition and key terms.",
        "Mathematical Foundations": "TODO: Notation, formulas and derivations.",
        "How It Works": "TODO: Step-by-step explanation.",
        "Algorithms and Models": "TODO: Variants and how they compare.",
        "Python Implementation": "TODO: Modular, typed and documented code.",
        "Practical Examples": "TODO: Worked examples on a catalogued dataset.",
        "Visualization": "TODO: Charts that build intuition.",
        "Model Evaluation": "TODO: Metrics and validation. Report only results you actually ran.",
        "Advantages and Limitations": "TODO: Strengths, weaknesses, assumptions and common mistakes.",
        "Comparisons with Alternatives": "TODO: Alternative approaches and when to prefer each.",
        "Real-World Use Cases": "TODO: Applications, including automotive or embedded examples where relevant.",
        "Exercises": "1. TODO: Beginner exercise.\n2. TODO: Intermediate exercise.\n3. TODO: Advanced exercise.",
        "Knowledge Check": "1. TODO: Why does this exist?\n2. TODO: When should you not use it?",
        "Summary": "TODO: Key takeaways.",
        "References": "- TODO: Add primary sources. See `REFERENCES.md` at the repository root.",
    }
    if "Comparison" in name or "_vs_" in name or area in ("Classical Machine Learning", "Deep Learning"):
        table = "\n".join(f"| {c} | TODO |" for c in CRITERIA)
        bodies["Algorithms and Models"] += f"\n\n| Comparison criterion | Notes |\n|---|---|\n{table}"
    for i, section in enumerate(SECTIONS, 1):
        add("markdown", f"## {i}. {section}\n\n{bodies[section]}")
        if section in CODE_SECTIONS:
            add("code", "")
    return json.dumps({
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }, indent=1, ensure_ascii=False)


def children(topics: dict, parent: str) -> list[str]:
    return [t for t in topics if t.startswith(parent + "/") and "/" not in t[len(parent) + 1:]]


def cheat_sheets(folder: str, area: str, topics: dict, cheat: str, extra: str) -> None:
    base = ROOT / folder / cheat
    modules = [t for t in topics if "/" not in t]
    files = ["01_Concepts_Cheat_Sheet", "02_Mathematical_Formulas", "03_Python_Code_Reference",
             "04_Model_Comparison", "05_Common_Mistakes", extra]
    links = "\n".join(f"- [{title(f)}]({f}.md)" for f in files)
    write(base / "README.md", f"# {area} Cheat Sheets\n\n{links}\n\n[Back to {area}](../README.md)")
    for name in files:
        head = f"# {area}: {title(name)}\n\n> Placeholder. Fill in as you complete each module.\n"
        if name == "04_Model_Comparison":
            body = "\n| Criterion | Option A | Option B | Option C |\n|---|---|---|---|\n" + "\n".join(
                f"| {c} | TODO | TODO | TODO |" for c in CRITERIA)
        else:
            columns = {
                "01_Concepts_Cheat_Sheet": "| Concept | One-line explanation | When to use |",
                "02_Mathematical_Formulas": "| Name | Formula | Symbols |",
                "03_Python_Code_Reference": "| Task | Snippet | Notes |",
                "05_Common_Mistakes": "| Mistake | Why it happens | Fix |",
            }.get(name, "| Item | Usage | Notes |")
            body = "".join(f"\n## {title(m)}\n\n{columns}\n|---|---|---|\n| TODO | TODO | TODO |\n" for m in modules)
        write(base / f"{name}.md", f"{head}{body}\n\n[Back to cheat sheets](README.md)")


def area_scaffold(folder, area, topics, cheat, extra, prereq) -> None:
    for topic, names in topics.items():
        directory = ROOT / folder / topic
        parts = topic.split("/")
        stems = [f"{i:02d}_{n}" for i, n in enumerate(names.split(", "), 1)]
        for stem, name in zip(stems, names.split(", ")):
            write(directory / f"{stem}.ipynb",
                  notebook(name, title(parts[-1]), area, prereq, f"{folder}/{topic}/{stem}"))
        subs = children(topics, topic)
        sub_links = "".join(f"- [{title(s.split('/')[-1])}]({s.split('/')[-1]}/README.md)\n" for s in subs)
        nb_links = "\n".join(f"- [{title(s)}]({s}.ipynb)" for s in stems)
        parent = title(parts[-2]) if len(parts) > 1 else area
        write(directory / "README.md",
              f"# {title(parts[-1])}\n\n## Notebooks\n\n{nb_links}\n\n"
              + (f"## Subtopics\n\n{sub_links}\n" if subs else "")
              + f"[Back to {parent}](../README.md)")
    links = []
    for topic in (t for t in topics if "/" not in t):
        links.append(f"- [{title(topic)}]({topic}/README.md)")
        links += [f"  - [{title(s.split('/')[-1])}]({s}/README.md)" for s in children(topics, topic)]
    links.append(f"- [Cheat Sheets]({cheat}/README.md)")
    existing = "".join(f"- [{label}]({f})\n" for label, f in EXISTING.get(folder, []))
    write(ROOT / folder / "README.md",
          f"# {area}\n\n**Prerequisites:** {prereq}\n\n## Modules\n\n" + "\n".join(links) + "\n\n"
          + (f"## Existing material\n\n{existing}\n" if existing else "")
          + "[Back to repository home](../README.md)")
    cheat_sheets(folder, area, topics, cheat, extra)


def notes_and_projects() -> None:
    notes = ["Python", "Mathematics", "Machine_Learning", "Deep_Learning", "Generative_AI", "AI_Agents", "MLOps"]
    write(ROOT / "notes" / "README.md", "# Notes\n\nFree-form study notes in Markdown.\n\n"
          + "\n".join(f"- [{title(n)}]({n}/README.md)" for n in notes)
          + "\n\n[Back to repository home](../README.md)")
    for n in notes:
        write(ROOT / "notes" / n / "README.md",
              f"# {title(n)} Notes\n\n- TODO: Add notes as `YYYY-MM-DD_topic.md`.\n\n[Back to notes](../README.md)")
    projects = ["01_Python_Projects", "02_Data_Analysis_Projects", "03_Machine_Learning_Projects",
                "04_Deep_Learning_Projects", "05_Generative_AI_Projects", "06_AI_Agent_Projects",
                "07_MLOps_Projects"]
    done = sorted(p.name for p in (ROOT / "projects").iterdir() if p.is_dir() and p.name not in projects)
    write(ROOT / "projects" / "README.md", "# Projects\n\n## By area\n\n"
          + "\n".join(f"- [{title(p)}]({p}/README.md)" for p in projects)
          + "\n\n## Existing projects\n\n" + "\n".join(f"- [{p}]({p}/)" for p in done)
          + "\n\n[Back to repository home](../README.md)")
    for p in projects:
        write(ROOT / "projects" / p / "README.md",
              f"# {title(p)}\n\n| Project | Goal | Status |\n|---|---|---|\n| TODO | TODO | Not started |\n\n"
              "Give each project its own folder with a `README.md`, `src/`, `tests/` and `requirements.txt`, "
              "following the [coding standards](../../CODING_STANDARDS.md).\n\n[Back to projects](../README.md)")


def global_docs() -> None:
    curriculum, progress = [], []
    for folder, area, topics, cheat, _, _ in AREAS:
        curriculum.append(f"### [{area}]({folder}/README.md)\n\n" + " · ".join(
            f"[{title(t)}]({folder}/{t}/README.md)" for t in topics if "/" not in t)
            + f" · [Cheat Sheets]({folder}/{cheat}/README.md)\n")
        total = sum(len(n.split(", ")) for n in topics.values())
        rows = "\n".join(
            f"| [{' / '.join(title(p) for p in t.split('/'))}]({folder}/{t}/README.md) | {len(n.split(', '))} | 0 | Not started |"
            for t, n in topics.items())
        progress.append(f"## {area} (0 / {total})\n\n| Module | Notebooks | Completed | Status |\n|---|---|---|---|\n{rows}\n")

    write(ROOT / "LEARNING_PROGRESS.md",
          "# Learning Progress\n\nStatus values: Not started, In progress, Done. A notebook counts as completed "
          "when it meets the [notebook standards](NOTEBOOK_STANDARDS.md#definition-of-done).\n\n" + "\n".join(progress))

    phases = [
        ("Phase 1: Foundations", [0, 1], "Write tested, typed Python and explain the core math."),
        ("Phase 2: Data", [2], "Take a raw dataset to a clean, explored, well-presented one."),
        ("Phase 3: Classical ML", [3], "Choose, train, evaluate and explain models without data leakage."),
        ("Phase 4: Deep Learning", [4], "Build and debug neural networks in PyTorch."),
        ("Phase 5: Generative AI", [5], "Build and evaluate RAG and fine-tuned LLM applications."),
        ("Phase 6: AI Agents", [6], "Build observable, secure tool-using agents."),
        ("Phase 7: MLOps", [7], "Deploy, monitor and retrain a model in production."),
    ]
    roadmap = ["# Learning Roadmap\n", "Phases build on each other. Docker, testing and experiment tracking are worth starting early.\n"]
    for name, ids, outcome in phases:
        roadmap.append(f"## {name}\n\n**Outcome:** {outcome}\n")
        for i in ids:
            folder, area, topics = AREAS[i][:3]
            steps = "\n".join(f"- [ ] [{title(t)}]({folder}/{t}/README.md)" for t in topics if "/" not in t)
            roadmap.append(f"### {area}\n\n{steps}\n")
        project = ["01_Python_Projects", "02_Data_Analysis_Projects", "03_Machine_Learning_Projects",
                   "04_Deep_Learning_Projects", "05_Generative_AI_Projects", "06_AI_Agent_Projects",
                   "07_MLOps_Projects"][len([r for r in roadmap if r.startswith("## ")]) - 1]
        roadmap.append(f"**Capstone:** [{title(project)}](projects/{project}/README.md)\n")
    write(ROOT / "LEARNING_ROADMAP.md", "\n".join(roadmap))

    # Draft only: the repository README is extended by hand, never by this script.
    write(Path(__file__).parent / "readme_draft.md", f"""# AI-Engineering-Journey

My Personal AI/ML Learning University: a progressive knowledge base from Python fundamentals to production AI systems.

## Purpose

Collect notebooks, cheat sheets, notes and projects that explain not only *how* algorithms work, but why they exist, their math, trade-offs, and professional implementation.

## Learning objectives

- Understand why each technique exists and its mathematical foundations.
- Know advantages, limitations and when to use each one.
- Compare alternatives with reproducible evidence.
- Apply them to real-world problems.
- Implement them with modular, reusable, tested code.

## Curriculum

{chr(10).join(curriculum)}
## Navigation

- [Learning roadmap](LEARNING_ROADMAP.md)
- [Learning progress](LEARNING_PROGRESS.md)
- [Notebook standards](NOTEBOOK_STANDARDS.md)
- [Coding standards](CODING_STANDARDS.md)
- [Model comparison standards](MODEL_COMPARISON_STANDARDS.md)
- [Dataset catalog](DATASET_CATALOG.md)
- [References](REFERENCES.md)
- [Notes](notes/README.md)
- [Projects](projects/README.md)

## Learning roadmap

Python and Mathematics → Data Analysis → Machine Learning → Deep Learning → Generative AI → AI Agents → MLOps. Details: [LEARNING_ROADMAP.md](LEARNING_ROADMAP.md).

## Project directory

```text
1. 01_Python/           5. 05_Deep_Learning/     notes/      study notes
2. 02_Mathematics/      6. 06_Generative_AI/     projects/   hands-on work
3. 03_Data_Analysis/    7. 07_AI_Agents/         .github/    Copilot instructions and skill
4. 04_Machine_Learning/ 8. 08_MLOps/
```

See the [project index](projects/README.md).

## Python environment

Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

[`requirements.txt`](requirements.txt) covers the core stack. Install heavier libraries (PyTorch, TensorFlow, Transformers, LangChain, LangGraph, MLflow, FastAPI) when you reach the module that needs them.

## Running notebooks

```bash
jupyter lab
```

Or open a `.ipynb` in VS Code and select the `.venv` kernel. Before committing, use *Restart Kernel and Run All*.

## Adding learning material

1. Pick the module folder and use the next number: `NN_Topic_Name.ipynb`.
2. Start from the [notebook template](.github/skills/ml-learning-mentor/templates/notebook-template.md).
3. Follow the [notebook](NOTEBOOK_STANDARDS.md) and [coding](CODING_STANDARDS.md) standards.
4. Link it from the module `README.md` and update [progress](LEARNING_PROGRESS.md).

With GitHub Copilot, ask it to use the [`ml-learning-mentor` skill](.github/skills/ml-learning-mentor/SKILL.md).
""")


for spec in AREAS:
    area_scaffold(*spec)
notes_and_projects()
global_docs()
