# A5 final check

Date: 2026-12-19 · Commit checked: `eefe503` (HEAD of `main`) · Checked in a clean `git clone` (committed files only), raw data and `training_table.csv` copied in.

## Result

- 6 of 7 checks pass; 1 has a small finding (jot-note rule, check 5)
- Nothing in the code was changed

## 1. Clean copy: pass

- Clone HEAD = repo HEAD = `eefe5037eeb97d094a6a53f42df9f7af90d17e69`
- Copied `project/data/raw/` and `project/data/processed/training_table.csv` (both git-ignored)

## 2. Import twice, with the bad files: pass

Command: `import_data.py --extra-lots project/A5/data/bad_lots.csv --extra-sales project/A5/data/bad_sales.csv`

| Count | Expected | Run 1 | Run 2 |
|---|---|---|---|
| lots | 324,103 | 324,103 | 324,103 |
| sales | 15,569 | 15,569 | 15,569 |
| past_sales | 15,559 | 15,559 | 15,559 |
| 2025 past_sales | 7,908 | 7,908 | 7,908 |
| rejected lots | 595 | 595 | 595 |
| rejected sales | 2 | 2 | 2 |

- Fingerprint (sha256 of all rows, ordered, first 16 chars): lots `ac5872bb59cd2c64`, sales `2c34759538a2b565`, past_sales `c052ed5128cac04d`; same in both runs
- `a5_rejects.csv` has 597 rows (595 + 2); all 6 fed-in records are in it, each with a reason:
  - ZIP `1143`: "ZIP must be 5 digits"
  - lot area `-500`: "lotarea must not be negative or text"
  - block `0`: "BBL: block must be 1-99999 and lot 1-9999"
  - year built `2090`: "yearbuilt must be 0 (unknown) or 1600-2025"
  - date `2025-13-45`: "date must be a real date"
  - price `abc`: "price must be a number, 0 or more"

## 3. Tests in the clone: pass

- `56 passed, 1 warning in 4.31s`; 0 skipped, 0 failed
- Files: `project/A4/tests`, `project/A5/tests`

## 4. Docker from the clone: pass

- `docker build -f project/A5/Dockerfile -t queens-predict-check .` built; ran with `a5.sqlite` mounted read only, host port 8010
- Status and JSON compared with `A5.md` Part 1; all match

| Request | Status | Matches A5.md |
|---|---|---|
| Good: 172-27 Brocher Road, 2025-09-15 | 200, BBL `4123890080`, 0.73, class 1, 341 sales | yes, exact |
| Address not found (999-99 Brocher Road) | 404 `address_not_found` | yes, exact |
| Ambiguous (104-26 126th Street, 11419) | 409 `ambiguous_address`, 2 candidates | yes, exact |
| Invalid date 2025-02-30 | 422 `invalid_date` | yes, exact |
| Date out of range 2026-03-01 | 422 `date_out_of_range` | yes, exact |
| No ZIP | 422 `invalid_address` | yes, exact |
| Not a home (lot 4072150041, class V0) | 422 `not_a_home` | yes, matches the message template |
| `GET /add?a=2&b=3` | 200 `{"sum":5}` | yes |

- Container stopped by id; image `queens-predict-check` removed; no containers left

## 5. Brief and Done-when: met, one jot-note finding

| Requirement | State | Where |
|---|---|---|
| Public repo has code, tests, `A5.md` | met (pushing is step 7, not done yet) | `project/A5/` |
| Part 1: intent, scope, exclusions, acceptance examples (good + 3 problems), changes from A3 | met | `A5.md` Part 1; 3 extra errors listed too |
| Part 2: schema and key, storage reason, rerun, contract, rejects with reasons, bad record shown, "when data changes" note | met | `A5.md` Part 2; `import_data.py` |
| Part 3: format decided, one/none/several lots, data from the import, A4 `features.py`, saved model | met | `A5.md` Part 3; `predict.py` |
| Part 4: `/predict` in the A2 app, Pydantic, trace fields, clear errors, Docker, copy-or-mount note | met | `A5.md` Part 4; `app/main.py`; `Dockerfile` |
| Part 5: parity, endpoint, contract tests | met | `A5.md` Part 5; 56 pass |
| Served model = holdout-scored model, experiment recorded | met by metadata: `exp01-logistic`, `1.0.0` in `model/metadata.json` and the response; holdout run itself not re-checked here | `A4/model/metadata.json` |
| `PROJECT.md` updated; open questions answered | met; one open question left: "When is A5 due?" (the brief has no date) | `project/PROJECT.md` |
| Recording, 8 minutes or less | not checked; the human makes it | n/a |

Jot-note rule (at most 4 top-level bullets per `###` heading; nested bullets count with their parent; no paragraphs):

| Heading | Bullets | Note |
|---|---|---|
| Part 1 · Scope: what it must do | 6 | over 4 |
| Part 1 · Acceptance examples | 5 | over 4 (1 after the JSON + 4 after the table) |
| All other headings | 0 to 4 | ok |

- No prose paragraphs found; the one-line "Run:", "Code:" and "Checked:" lines are single sentences
- Tables are not counted as bullets

## 6. Numbers: pass

| Stated in A5.md | Checked against | Result |
|---|---|---|
| 324,103 lots · 15,559 past sales · 7,908 in 2025 | clone import output and sqlite counts | match |
| 15,569 sales; 10 without a clean lot | 15,569 − 15,559 | 10 |
| 591 lots without a ZIP | 595 rejected lots − 4 fed-in | 591 |
| 91.7% right lot | `project/A3/evidence/address_lookup.md` (7,249 of 7,908) | match |
| 47 MB | `a5.sqlite` is 47,325,184 bytes | match |
| 8 KB model | `model.joblib` is 7,883 bytes | match |
| 99.5% classes A, B, C, S | `training_table.csv` (7,894 rows), first letter in A/B/C/S: 99.54% | match |
| 341 comparison sales, 0.73 | live response, and `A4/model/example.json` (`n_comparison_sales` 341, probability 0.7305) | match |
| 56 passed | pytest run in the clone | match |
| "about 4 seconds" | 4.31 s | match |

- Minor wording gap: `A5.md` Part 2 quotes the lot-area reason as "lotarea must not be negative"; the file says "lotarea must not be negative or text"
- Not re-checked: the 500-home and 100-home parity counts (the 100-home one runs inside the 56 tests), "image holds only 8 files", the A4 split check

## 7. Privacy: pass

- `git ls-files` (132 files) has no speaking or recording notes, `.docx`, video, audio, `.sqlite`, rejects csv or raw data; the only raw-path file is `project/data/raw/.gitkeep`
- `git log --format='%ae' | sort -u`: only `112135162+BROOKSGATE@users.noreply.github.com`

## Other findings

- The main repo has an uncommitted change: `project/A4/experiments/results.csv` (one line; the `git_commit` of `exp01-logistic` changes from `83d56cb` to `ff34067`, no numbers change). It was there before this check started. Decide whether to commit or restore it before pushing

## Not checked

- Another computer or another OS (this was macOS, one Docker install, cached layers)
- Docker build with no cache or a cold network
- Apple-silicon versus Intel images
- The recording (8 minutes or less) and the follow-up conversation
- The holdout run and A4 results (not re-run)
- The GitHub push and how the public repo looks
- Copy-and-paste of commands from `A5.md` on a shell other than zsh

## After the check: the walk test, and fixes

A fresh session read the repo with no other context (read only), the same day.

- **Found a crash:** `/predict` returned `500` for 196 of 400 sampled homes, e.g. `97-32 75 Street, 11416`, when a ZIP or building class was a top reason
  - Fixed in `predict.py` (only the chosen reasons are worded); after the fix, 400 homes: 399 answered, 1 refused as ambiguous, 0 crashed
  - New test `test_predict_answers_150_real_homes_without_crashing`; it failed before the fix
- **Found thin ZIPs were not refused:** now `422 too_few_comparison_sales` under 20 past sales, as A4's labels required; new test and a Part 1 row
- **Stale docs fixed:** README (A5 run section, run order), AGENTS.md A5 row, GLOSSARY (request dates, error codes, PSI), architecture.md, workflow.md; jot-note headings split in A5.md
- After the fixes: 58 tests pass; the rebuilt container answers the fixed address (`200`), the thin ZIP (`422`) and Brocher Road (`200`, 0.73)
