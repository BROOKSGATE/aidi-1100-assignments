# Logistic regression and CatBoost, against a size-rule benchmark

A4 compares logistic regression (explainable weights) with CatBoost (strong on tables with categories such as ZIP and building class), and both must beat a size rule: "above if the home's floor area is bigger than its comparison sales' median floor area". The pair sets the preprocessing (A3 Part 3.2), the explanation method (3.9) and the serving code in A5, so swapping a model later means redoing those. Decided 2026-12-14.

## Considered Options

- Random forest or XGBoost instead of CatBoost: both need ZIP and building class turned into numbers first; CatBoost handles them directly.
- Majority-class benchmark: always gives AUC 0.5, so it can't show whether a model ranks homes better than the obvious.
