# Address lookup

Can the address on a 2025 eligible sale find its own PLUTO 24v2 lot?
Script: `project/A3/eda/address_lookup.py`.

| Method | Finds the right lot |
|---|---|
| exact text match | 59.9% |
| cleaned address + ZIP (ordinals, ST → STREET, …) | 91.7% (7,249 of 7,908) |

The rest need a fuller address cleaner or NYC's geocoder (address → BBL), decided in A5.
