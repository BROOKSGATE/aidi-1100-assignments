"""Small made-up sales, so every expected answer can be worked out by hand."""
import pandas as pd


def sales(n, date, price=500_000, zipcode=11434, bldgarea=1600, unitsres=1, numbldgs=1):
    """n identical past sales on one date."""
    row = {"zipcode": zipcode, "date": pd.Timestamp(date), "price": price,
           "bldgarea": bldgarea, "unitsres": unitsres, "numbldgs": numbldgs}
    return pd.DataFrame([row] * n)
