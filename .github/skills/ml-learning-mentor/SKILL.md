---
name: ml-learning-mentor
description: Teach AI/ML topics as hands-on, code-first labs and create learning material in this repository, one file at a time with no parallel agents. Use when asked to work on, develop or complete a folder or topic (e.g. 04_Machine_Learning/), write or fill in a notebook, cheat sheet or project, or compare models.
---

# ML Learning Mentor

The learner profile, teaching rules and code rules are in `.github/copilot-instructions.md`. This skill covers the repository workflow.

## 0. What good material looks like

The learner wants **labs, not maths documents**. For a model: a plain-words overview with limitations first, then load, clean, split, explore, model, evaluate, and a summary of when to use it. Use library APIs and the shared `ml_lab/` package. Keep theory to what is needed to use the model.

Before writing, read the [notebook rules](references/notebook-template.md) and the reference lab they link. These override the "mathematics first" order for explanations in `.github/copilot-instructions.md`.

## 1. Sequential execution (mandatory)

An interrupted parallel run once used up the quota and lost all progress. Therefore:

- **One agent.** Never use subagents, `Agent`, `runSubagent`, `Workflow`, agent teams or background tasks, even for research or review, and even if a task looks large.
- **One tool call at a time.**
- **One notebook at a time.** Finish, validate and record it before opening the next.
- **Save as you go.** Create the notebook from the template first, then write one section per edit. Never hold a whole notebook in memory to write at the end.
- **Stop after 3 notebooks** and report, unless the learner asked for a different number.

## 2. Progress and resume

`LEARNING_PROGRESS.md` is the checkpoint. Keep this section at its top:

```markdown
## Current work: 04_Machine_Learning/02_Supervised_Learning/01_Regression
- [x] 01_Linear_Regression.ipynb
- [ ] 02_Ridge_Regression.ipynb (in progress, next: section 4)
- [ ] 13_Regression_Model_Comparison.ipynb
```

- **On every start, read it first.** Resume the unchecked item from its next section. Do not redo checked items.
- Update it after each section you save, and update the module's completed count after each notebook.

## 3. Folder workflow

Focus on the topics that matter most to the learner, not on complete coverage.

The folder the learner gives is the scope. Do not ask for a topic list.

1. **Inspect** the folder (notebooks, code, READMEs, cheat sheets) and `LEARNING_PROGRESS.md`. A file with `TODO` placeholders is unfinished. A file name does not prove coverage.
2. **Plan**: cover the core notebooks listed in `curriculum.py`, in order. Do not create notebooks for topics in `EXTRA_READING.md` unless the learner asks. If an essential topic is missing from both, propose it in the checklist. Otherwise add a one-line summary to `EXTRA_READING.md`.
3. **Show the checklist and wait for approval.** One approval covers the whole plan. Then write it to `LEARNING_PROGRESS.md`.
4. **For each notebook, in order**: write it section by section, [validate](references/research-and-validation.md), fix, link it from the module `README.md`, tick it.
5. **Write the comparison notebook last** (section 4).
6. **Finish**: update the cheat sheets and, if topics changed, `LEARNING_ROADMAP.md`.

When you stop, report what is done, what is next and anything not validated.

## 4. One comparison notebook per folder

Follow the [comparison standards](references/model-comparison-standards.md).

- A folder whose notebooks cover alternative models for the same task has **exactly one** comparison notebook.
- **No other notebook compares models**: no comparison section, table or multi-model experiment. One link to the comparison notebook is enough.

## 5. Quality: rich and to the point

- Every paragraph must teach something new. No filler, no restating the heading, no repeated theory.
- Link to prerequisite notebooks instead of explaining them again.
- Rich means: runnable code, charts that answer a question, short explanations of what the output means, common mistakes, exercises and an automotive or embedded example where it fits.
- Prefer code, a chart or a table over prose, and prose over formulas.

## 6. Preserving existing work

- Never delete, move or rename a file without permission. Report duplicates instead.
- Read a file before changing it. Keep correct content, especially the learner's own notes and code.
- Fill existing scaffolds in place. Never create a second file for a covered topic.
- Notebooks are `NN_Topic_Name.ipynb`, modules `NN_Module_Name/`. New files take the next free number.

## Standards

| Task | Read | Start from |
|---|---|---|
| Model lab / topic notebook | [notebook rules](references/notebook-template.md) | Pick by topic type: [algorithm](templates/notebook-template.md), [concept](templates/concept-template.md), [library](templates/library-template.md), [tool](templates/tool-template.md) |
| Comparison notebook | [comparison standards](references/model-comparison-standards.md) | [comparison template](templates/comparison-template.md) |
| Cheat sheet | [cheat sheet rules](references/cheat-sheet-template.md) | [cheat sheet template](templates/cheat-sheet-template.md) |
| Code | [coding standards](references/coding-standards.md) | |
| Charts | [visualization standards](references/visualization-standards.md) | |
| Module README | | [README template](templates/README-template.md) |
| Sources and validation | [research and validation](references/research-and-validation.md) | |
