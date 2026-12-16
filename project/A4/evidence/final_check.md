# Final check · 2026-12-15

A clean clone of commit `12a185e`, given only the raw data files, on the same
Mac and packages. Each acceptance check is from `A4.md` Part 1.

| Check | Result |
|---|---|
| Reference counts: 7,908 · 7,894 · 3,750 (54.1%) · 4,144 (53.1%) | ✅ all match (`build_table.py`) |
| January–June rows the models train on: 3,723 | ✅ |
| Rebuilding the table gives the same table | ✅ same SHA-256, `cb581fbe…a534a5` |
| Re-running an experiment gives the same 5 fold scores | ✅ all 5 runs, from their configs |
| Holdout log: one scoring run, after the model was chosen | ✅ `final.yaml` in `a37c280`, log in `5d46d76`; a second run is refused |
| Saved model gives the saved example's features and prediction | ✅ saving again gives identical files |
| Tests | ✅ 15 pass |

- The only file that changed was `results.csv`: its commit IDs name the commit that ran
- Shuffled labels score 0.483 (run 1) and 0.489 (run 3), about what guessing gets (0.5), so the training code shows no sign of leaking the answer
- Fixed after this check: the runner crashed in a ZIP download, because it asks Git for the commit. Runs 0 and 1 now give the same scores there too
- Not tested: another computer or operating system
