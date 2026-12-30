# Notebook Standards

## Structure

One `# Topic Name` title, a short introduction and a table of contents, followed by these `##` sections in order:

1. Learning Objectives
2. Prerequisites
3. Introduction
4. Conceptual Understanding
5. Mathematical Foundations
6. How It Works
7. Algorithms and Models
8. Python Implementation
9. Practical Examples
10. Visualization
11. Model Evaluation
12. Advantages and Limitations
13. Comparisons with Alternatives
14. Real-World Use Cases
15. Exercises
16. Knowledge Check
17. Summary
18. References

Keep a section that does not apply and say why in one line.

Older scaffolds have 17 sections. When you develop one, add *Comparisons with Alternatives* as section 13, renumber the later headings and update the table of contents.

## Section expectations

| Section | Content |
|---|---|
| Conceptual Understanding, How It Works | Intuition first, then step-by-step explanation with a small worked example |
| Mathematical Foundations | Every symbol defined; derivations explained, not just stated |
| Python Implementation | An educational from-scratch version where it aids understanding, then the professional library version, under separate `###` headings |
| Model Evaluation | Experiments with a baseline, stated metrics and an interpretation of the results |
| Comparisons with Alternatives | When to prefer this approach or another, per the [comparison standards](model-comparison-standards.md) |
| Exercises | Beginner to advanced, with hints at most; include hands-on experiments |
| Knowledge Check | Questions that test reasoning, not recall |

## Format

- Valid nbformat 4.5 JSON that passes `nbformat.validate`. Never zero bytes.
- File name: `NN_Topic_Name.ipynb`.
- Define symbols before using them in LaTeX.

## Definition of done

- No TODO placeholders remain.
- *Restart Kernel and Run All* succeeds.
- Random seeds are set and the dataset source is stated.
- Code follows the [coding standards](coding-standards.md).
- Every number and chart comes from executed code.
- Exercises are included without their solutions inline.
- Sources are cited.
