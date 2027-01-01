# Notebook Standards

For topic notebooks. Comparison notebooks follow the [comparison standards](model-comparison-standards.md).

## Structure

A `# Topic Name` title, one-paragraph introduction (the problem it solves), learning objectives, prerequisites as links, and a table of contents. Then these `##` sections:

| # | Section | Content |
|---|---|---|
| 1 | Intuition | Why it exists, the core idea, an everyday or automotive analogy |
| 2 | Mathematics | Define each symbol before use; explain each derivation step; one numeric example by hand |
| 3 | How It Works | The algorithm step by step, with a diagram or small trace |
| 4 | Implementation | `### From scratch` (if it aids understanding) and `### With the library`; each code cell followed by a line-by-line explanation and the reason for each design choice; tests with edge cases |
| 5 | Experiments and Visualization | Real or labelled synthetic data, simple baseline, metrics, charts, the effect of the main hyperparameters, interpretation |
| 6 | When to Use It | Strengths, limitations, assumptions, key hyperparameters, complexity, real-world uses. About this method only |
| 7 | Common Mistakes | Mistake, why it happens, fix |
| 8 | Exercises and Knowledge Check | Beginner to advanced, hints only, no solutions; questions that test reasoning |
| 9 | Summary and References | Key takeaways, cited sources, link to the folder's comparison notebook |

If a section does not apply, say why in one line. A non-algorithm topic (a language feature, a tool) keeps the same order.

## Older scaffolds

Scaffolds with 18 sections are placeholders. When developing one, replace the skeleton with this structure, drop its `TODO` comparison tables, and keep anything the learner wrote.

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
