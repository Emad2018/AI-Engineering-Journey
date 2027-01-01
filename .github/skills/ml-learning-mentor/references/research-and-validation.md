# Research and Validation Standards

## Sources

Prefer, in order: official documentation, original research papers, established textbooks, recognized educational resources.

- Cite only sources you have actually opened or can verify. Give author, title, year and link or DOI.
- If web access is unavailable, say so and mark unchecked references as `unverified`.
- Check current library APIs and deprecations against the official documentation for the installed version.
- Never invent sources, citations, quotes or results.
- Add widely reused sources to the root `REFERENCES.md` and datasets to `DATASET_CATALOG.md`.

## Validation

Run these yourself, one at a time, on each file before starting the next. Do not delegate review to another agent.

| Check | How |
|---|---|
| Notebook format | `python -c "import nbformat,sys; nbformat.validate(nbformat.read(sys.argv[1], 4))" PATH` |
| Notebook runs top to bottom | `jupyter nbconvert --to notebook --execute --inplace PATH` |
| Python modules | `pytest` on the topic's tests |
| Mathematics | Check formulas against a source; verify key results numerically in code |
| Experiments | Text matches the executed output; no leakage; seeds set |
| References and links | Relative links resolve; external links open |

If a check cannot run (missing package, GPU, API key, network), report it and do not mark the material as done.
