# Notebook Standards

For topic notebooks. Comparison notebooks follow the [comparison standards](model-comparison-standards.md).

## Structure

Every notebook has the same frame. Only the middle depends on the topic type.

**Start:** `# Topic Name`, a one-paragraph introduction (the problem it solves), objectives, prerequisites as links, table of contents, then **Intuition**.
**End:** **Common Mistakes** (mistake, cause, fix), **Exercises and Knowledge Check** (hints only, no solutions), **Summary and References**.

| Topic type | Template | Middle sections |
|---|---|---|
| Algorithm or model | [notebook](../templates/notebook-template.md) | Mathematics, How It Works, Implementation, Experiments and Visualization, When to Use It |
| Math concept | [concept](../templates/concept-template.md) | Definition and Notation, Worked Examples, Check in Code, Where ML Uses It |
| Language or library | [library](../templates/library-template.md) | How It Works, Examples and Tests, When to Use It |
| Tool or system | [tool](../templates/tool-template.md) | Architecture, Hands-on Setup, Troubleshooting, Production Use |

Choose the type while planning and show it in the checklist. Drop a section that does not apply, saying why in one line. Do not invent new sections.

## Section expectations

| Section | Content |
|---|---|
| Mathematics, Definition and Notation | Define each symbol before use; explain each step |
| Worked Examples | Small numbers, solved step by step |
| How It Works, Architecture | Step by step, with a diagram or trace |
| Implementation | From scratch where it aids understanding, then the library version |
| Any code cell | Followed by a line-by-line explanation and the reason for each design choice; tests with edge cases |
| Experiments and Visualization | Baseline, metrics, charts, effect of the main hyperparameters, interpretation |
| When to Use It, Production Use | Strengths, limitations, real-world uses, about this topic only |

## Older scaffolds

Scaffolds with 17 sections are placeholders. When developing one, replace the skeleton with the template for its topic type, drop its `TODO` comparison tables, and keep anything the learner wrote.

## Format

- Valid nbformat 4.5 JSON that passes `nbformat.validate`. Never zero bytes.
- File name: `NN_Topic_Name.ipynb`.

## Definition of done

- No `TODO` placeholders remain.
- *Restart Kernel and Run All* succeeds.
- Random seeds are set and the dataset source is stated.
- Code follows the [coding standards](coding-standards.md).
- Every experimental number and chart comes from executed code.
- Exercises have no inline solutions.
- Sources are cited.
- No model comparison outside the comparison notebook.
