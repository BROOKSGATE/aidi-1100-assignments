# Feature code starts from the PLUTO record, not the address

`features.py` takes a lot's PLUTO record, a sale date and the past eligible sales, and returns the features; A5 finds the lot from the address first, then calls the same code. The A4 brief asks for the record and the date. Past sales are added because "size vs comparison homes" needs the comparison sales' floor areas, and the code uses only those dated before the sale date. Decided 2026-12-15.

## Considered Options

- Address and date in, as the harness first said: training sales already have a BBL, so looking them up by address would lose the 8.3% whose address doesn't match (`project/A3/evidence/address_lookup.md`).
- PLUTO record and date only: "size vs comparison homes" would have to be calculated somewhere else, and A5 could calculate it differently.
