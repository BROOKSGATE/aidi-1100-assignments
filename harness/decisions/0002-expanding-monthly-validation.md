# Expanding monthly windows, holdout used once

Models are developed on January–June 2025 with 5 expanding monthly folds (train Jan → test Feb, …, train Jan–May → test Jun), not a random or stratified split, and July–December 2025 is scored once at the end of A4. A random split would train on later sales and test on earlier ones, and each sale's 12-month comparison window overlaps its neighbours', so scores would look better than they really are. Decided 2026-12-14.
