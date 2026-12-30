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
13. Real-World Use Cases
14. Exercises
15. Knowledge Check
16. Summary
17. References

Keep a section that does not apply and say why in one line.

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
