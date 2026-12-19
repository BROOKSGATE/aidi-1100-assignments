# AIDI 1100 — Assignments 3, 4, 5

One project across three assignments: predict whether a Queens home sale will be
**above the median** of recent comparable sales in its ZIP code.

| Assignment | What | Folder | Status |
|---|---|---|---|
| A3 | Harness, framing, research decisions, features (no model code) | [`project/A3/`](project/A3/) | Submitted |
| A4 | Training data pipeline, train and compare models | [`project/A4/`](project/A4/) | Submitted |
| A5 | Serve the model with FastAPI + prediction-time pipelines | [`project/A5/`](project/A5/) | Built; recording and submission left |

Briefs: [A3](project/A3/brief.md), [A4](project/A4/brief.md), [A5](project/A5/brief.md). A4 results: [`project/A4/A4.md`](project/A4/A4.md). A5 write-up: [`project/A5/A5.md`](project/A5/A5.md)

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
  decisions/             decision records
.claude/skills/          pointers so Claude Code finds harness/skills/
project/                 what the agent produces
  PROJECT.md             where the work is now
  A3/                    A3.md, brief.md, evidence/ (EDA screenshots, counts)
  A4/                    A4.md, pipeline, experiments, saved model
  A5/                    A5.md, import, pipeline, app/ (A2 app + /predict), Dockerfile, tests
  data/raw/              downloaded source files (not committed)
  data/processed/        built tables (not committed)
```

## Run A4

From the repo root, with Python 3.14 and the three data files below in place:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python project/A4/build_table.py          # raw files -> labelled table, checks the counts
.venv/bin/python -m pytest project/A4/tests         # features, labels, saved model
.venv/bin/python project/A4/run_experiment.py project/A4/experiments/exp01-logistic/config.yaml
```

Any other run: swap in its `config.yaml`. The holdout was scored once, so
`score_holdout.py --open-holdout` refuses to run again.

## Run A5

From the repo root, after the A4 setup above. Run the import first: the container mounts its output.

```bash
.venv/bin/python project/A5/import_data.py --extra-lots project/A5/data/bad_lots.csv --extra-sales project/A5/data/bad_sales.csv
docker build -f project/A5/Dockerfile -t queens-predict .
docker run --rm -p 8000:8000 -v "$PWD/project/data/processed/a5.sqlite:/srv/project/data/processed/a5.sqlite:ro" queens-predict
curl -X POST http://localhost:8000/predict -H 'Content-Type: application/json' -d '{"address": "172-27 Brocher Road, Queens, NY 11434", "proposed_sale_date": "2025-09-15"}'
.venv/bin/python -m pytest -q project/A4/tests project/A5/tests
```

The import writes `project/data/processed/a5.sqlite` and the rejects file
`a5_rejects.csv` (not committed). Problem addresses to try are in
[`A5.md`](project/A5/A5.md) Part 1.

## Data sources (A3 supported track)

- 2024 Queens sales workbook — NYC Department of Finance rolling sales
- 2025 Queens sales workbook — NYC Department of Finance rolling sales
- PLUTO 24v2 (CSV) — NYC Department of City Planning

Links are in the [A3 brief](project/A3/brief.md). Large files stay out of git. Put them here:

- `project/data/raw/2024_queens.xlsx`
- `project/data/raw/2025_queens.xlsx`
- `project/data/raw/pluto/pluto_24v2.csv` (unzipped)
