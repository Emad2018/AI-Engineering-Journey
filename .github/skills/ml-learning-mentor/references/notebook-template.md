# Notebook Standards

Algorithm and model notebooks are **hands-on labs**. Other topic types are lighter. Comparison notebooks follow the [comparison standards](model-comparison-standards.md).

**Reference lab, read it before writing one:** [Logistic Regression](../../../../04_Machine_Learning/02_Supervised_Learning/02_Classification/01_Logistic_Regression.ipynb). Match its depth, tone and code style.

## Lab structure (algorithm or model)

| # | Section | Must contain |
|---|---|---|
| top | The method in one minute | What it does, how (plain words), why use it, limitations, lab goal, prerequisites. No formulas |
| 0 | Setup | Install command, imports, which shared modules are used |
| 1 | Load | Dataset, its source (say if synthetic), first rows |
| 2 | Clean | Quality report before and after; each fix justified |
| 3 | Split | Why this split fits the data (stratified, group, time) |
| 4 | Explore | Training data only. Each chart starts with a question and ends with what it means |
| 5 | Model | "Just enough theory", baseline, model through the shared pipeline, cross-validation, main hyperparameters |
| 6 | Evaluate | Test metrics, error charts, what the errors cost |
| 7 | Interpret | What the model learned and how much to trust it |
| 8 | Where it breaks | Run a case that shows a limitation |
| 9 | Summary: when to use it | "Use it when / Do not use it when" table |
| end | Common mistakes, Your turn, References | Predict-then-run exercises with hints only |

## Rules that keep a lab a lab

- **Code leads.** Each step is: short reason, code, output, what it means.
- **Theory is a guest.** At most one "Just enough theory" block, about 10 lines, limited to what is needed to use and tune the model. No derivations. Deeper maths belongs in `02_Mathematics/`; link to it.
- **High-level APIs first.** Use scikit-learn (`Pipeline`, `ColumnTransformer`, `cross_validate`, `*Display`, `TunedThresholdClassifierCV`) and pandas. Do not implement an algorithm from scratch unless the learner asks.
- **Shared code lives in `ml_lab/`** (see [pipeline code](coding-standards.md#shared-pipeline)). A notebook calls it and does not redefine it.
- Explain code by what and why, in short bullets. Do not narrate obvious lines.
- A few sentences per markdown cell. Prefer a chart or table to a paragraph.

## Other topic types

| Topic type | Template | Middle sections |
|---|---|---|
| Algorithm or model | [lab](../templates/notebook-template.md) | as above |
| Math concept | [concept](../templates/concept-template.md) | Definition and Notation, Worked Examples, Check in Code, Where ML Uses It |
| Language or library | [library](../templates/library-template.md) | How It Works, Examples and Tests, When to Use It |
| Tool or system | [tool](../templates/tool-template.md) | Architecture, Hands-on Setup, Troubleshooting, Production Use |

These also start with a plain-words overview (what, why, limitations) and show code early. Choose the type while planning and show it in the checklist. Drop a section that does not apply, saying why in one line.

## Older scaffolds

Scaffolds with 17 sections are placeholders. Replace the skeleton with the template for the topic type, drop its `TODO` tables and keep anything the learner wrote.

## Format

- Valid nbformat 4.5 JSON that passes `nbformat.validate`. Never zero bytes.
- File name: `NN_Topic_Name.ipynb`.

## Definition of done

- No `TODO` placeholders remain.
- *Restart Kernel and Run All* succeeds without warnings; outputs are saved.
- You have looked at every chart and the text matches it and the printed numbers.
- Random seeds are set and the dataset source is stated.
- The method overview is first and the "when to use it" table is present.
- The theory block is short and no pipeline code is copied between notebooks.
- Code follows the [coding standards](coding-standards.md) and `pytest` passes.
- Exercises have no inline solutions.
- Sources are cited.
- No model comparison outside the comparison notebook.
