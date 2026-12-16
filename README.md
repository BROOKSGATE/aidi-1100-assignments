# AIDI 1100 — Assignments 3, 4, 5

One project across three assignments: predict whether a Queens home sale will be
**above the median** of recent comparable sales in its ZIP code.

| Assignment | What | Folder | Status |
|---|---|---|---|
| A3 | Harness, framing, research decisions, features (no model code) | [`project/A3/`](project/A3/) | In progress |
| A4 | Training data pipeline, train and compare models | [`project/A4/`](project/A4/) | In progress |
| A5 | Serve the model with FastAPI + prediction-time pipelines | [`project/A5/`](project/A5/) | Not started |

Assignment brief: [`project/A3/brief.md`](project/A3/brief.md) (copy of <https://github.com/bipin-a/aidi-1100-2026/blob/main/Assignments/Assignment3.md>)

## Layout

Agents start at [`AGENTS.md`](AGENTS.md) (`CLAUDE.md` points to it).

```
AGENTS.md                entry file: project, rules, routes, working style
harness/                 how the agent works
  stages/                one stage file per assignment, plus Learn
  skills/                skill text and CREDITS.md (sources, licences)
  experiments.md         how to run, record and compare model runs
  GLOSSARY.md            domain terms
  voice.md               how to write
  decisions/             decision records (created when first needed)
.claude/skills/          pointers so Claude Code finds harness/skills/
project/                 what the agent produces
  PROJECT.md             where the work is now
  A3/                    A3.md, brief.md, evidence/ (EDA screenshots, counts)
  A4/                    A4.md, pipeline, experiments, saved model
  A5/                    serving app (later)
  data/raw/              downloaded source files (not committed)
  data/processed/        built tables (not committed)
```

## Data sources (A3 supported track)

- 2024 Queens sales workbook — NYC Department of Finance rolling sales
- 2025 Queens sales workbook — NYC Department of Finance rolling sales
- PLUTO 24v2 (CSV) — NYC Department of City Planning

Download into `project/data/raw/`. Large files stay out of git.
