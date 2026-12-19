# Queens above-median sales

Terms for predicting whether a Queens one- to three-family home sale will be
above the median of recent comparable sales in its ZIP. Definitions follow the
A3 brief; `grill-with-docs` sharpens them as decisions are made.

## Data

**PLUTO**:
NYC's tax-lot table; this project uses release 24v2 (May 2024) for the ZIP and
property facts of each **lot**.
_Avoid_: tax roll, lot file

**Lot**:
One tax lot, identified by its **BBL**; the unit a property address resolves to.
_Avoid_: parcel, property (when the lot is meant)

**BBL**:
Borough, block and lot: the key that joins a sale to its **PLUTO** lot.
_Avoid_: lot ID, parcel number

**Sale**:
One recorded transfer of a **lot** in the 2024 or 2025 Queens sales workbooks.
_Avoid_: transaction, deal

**Eligible sale**:
A **sale** in building class categories `01`–`03` (one- to three-family homes),
with a recorded price of $10,000 or more, matched to a **PLUTO** lot with a
valid ZIP.
_Avoid_: valid sale, clean sale

**Repeat sale**:
A later **eligible sale** of a **lot** that already sold in the same year; it is its own **training row**.
_Avoid_: resale, flip

**Shared mega-lot**:
A **lot** with more than 3 residential units or buildings in **PLUTO**, where many homes share one tax lot; its **PLUTO** facts describe the whole lot, not one home. Its sales stay as **comparison sales** for price, but not for size comparisons.
_Avoid_: co-op lot, big lot

**Duplicate sale**:
Two records with the same **lot**, date and price; only one is kept.
_Avoid_: repeat sale (that is a different sale)

## Label

**Comparison window**:
The 12 months before a **sale**, ending the day before its sale date.
_Avoid_: lookback, history window

**Comparison sales**:
The **eligible sales** in the same PLUTO ZIP during the **comparison window**.
_Avoid_: comps (in writing), neighbours

**Comparison median**:
The median price of the **comparison sales**.
_Avoid_: ZIP median, market median

**Above-median label**:
`1` when an **eligible sale**'s price is above its **comparison median**; `0`
when equal or below.
_Avoid_: target, high-price flag

**Skipped sale**:
An **eligible sale** with fewer than 20 **comparison sales**; it gets no
**above-median label**.
_Avoid_: dropped row, thin sale

**Training row**:
One **eligible sale** from 2025 that has an **above-median label** (so not a **skipped sale**).
_Avoid_: record, observation

## Splits

**Development period**:
**Eligible sales** dated January–June 2025, used for training, tuning and
cross-validation.
_Avoid_: train set (it also holds validation folds)

**Size-rule benchmark**:
Scores a home by its floor area ÷ the median floor area of its **comparison sales** (not on a **shared mega-lot**) and predicts `1` when that ratio is above 1; every model must beat its ROC AUC.
_Avoid_: baseline (too vague), dummy model

**Monthly fold**:
One step of cross-validation in the **development period**: train on every month up to a point, test on the next month.
_Avoid_: random fold, split

**Holdout**:
**Eligible sales** dated July–December 2025, used once for the final evaluation. The lectures call this "out of sample" (OOS).
_Avoid_: test set, validation set

## Experiments

**Experiment**:
One **dataset version** plus one model and its settings, scored on every **monthly fold**.
_Avoid_: run, trial (one try inside a tuning search)

**Experiment config**:
The file that lists everything needed to repeat an **experiment**.
_Avoid_: manifest, settings file

**Dataset version**:
The raw files, row filters and features an **experiment** trains on; changing any of them makes a new one.
_Avoid_: dataset (when the version matters)

**Calibration**:
How well probabilities match what happens: of homes given about 70%, about 70% should sell above. Measured with the **Brier score**.
_Avoid_: accuracy, confidence

**Brier score**:
The average squared gap between the predicted probability and the real 0 or 1; lower is better. Reported next to ROC AUC, not used to pick the winner.
_Avoid_: error, loss

## Serving

**Acquisitions analyst**:
The model's user: screens many Queens homes and decides which to send for a full valuation.
_Avoid_: investor, buyer, user (when this role is meant)

**Request**:
A Queens address and a proposed sale date from 2025-01-02 to 2026-01-01, sent to the model.
_Avoid_: query, input row

**Response**:
What the model returns for a **request**: the **above-median label**, its probability, the top reasons, and how many **comparison sales** the median rests on.
_Avoid_: prediction (when the whole reply is meant), output

**Proposed sale date**:
The date in a **request** that features and the **comparison window** are
measured from.
_Avoid_: as-of date, prediction date

**Address lookup**:
Turning a **request**'s address and ZIP into a **BBL** by cleaning the address and matching it to **PLUTO**; the first step of every feature.
_Avoid_: geocoding (that's one way to do it, not the step)

**Not supported**:
The **response** when a **request** can't be scored, with an error code: no **lot** (`address_not_found`), several **lots** (`ambiguous_address`), not a home or a **shared mega-lot** (`not_a_home`), or under 20 **comparison sales** (`too_few_comparison_sales`).
_Avoid_: error, unknown

**Leakage**:
A feature that uses information from after the **proposed sale date**, such as the sales workbook's `BUILDING CLASS AT PRESENT`; it makes scores look better than any real **request** could get.
_Avoid_: cheating, data snooping

**Drift**:
A shift between the data the model learned from and the **requests** it gets
in service, in feature values or in the share of `1`s predicted.
_Avoid_: decay, data change

**PSI**:
Population stability index: a single number for how far a feature's
distribution has moved between two periods; used in A4 to compare January–June with July–December (A5 has no drift monitoring).
_Avoid_: stability score
