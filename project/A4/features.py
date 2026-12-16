"""Features for one home on one sale date. A5 imports this file unchanged.

It imports nothing else from this project, and uses only past sales dated before
the sale date, so no feature can see the future.
"""
import pandas as pd

# In the order the models get them (A3.md Part 4).
FEATURES = ["zipcode", "bldgclass", "bldgarea", "lotarea", "numfloors",
            "age_at_sale", "area_per_unit", "size_vs_comparison"]
MISSING = float("nan")


def comparison_sales(zipcode, sale_date, past_sales: pd.DataFrame) -> pd.DataFrame:
    """Eligible sales in the same ZIP in the 12 months ending the day before the sale."""
    end = pd.Timestamp(sale_date)
    start = end - pd.DateOffset(months=12)
    dates = past_sales["date"]
    return past_sales[(past_sales["zipcode"] == zipcode) & (dates >= start) & (dates < end)]


def on_mega_lot(lots):
    """More than 3 homes or buildings on one lot: PLUTO describes the community, not the home."""
    return (lots["unitsres"] > 3) | (lots["numbldgs"] > 3)


def typical_floor_area(zipcode, sale_date, past_sales: pd.DataFrame) -> float:
    """Median floor area of the comparison sales that are normal homes."""
    homes = comparison_sales(zipcode, sale_date, past_sales)
    return homes.loc[~on_mega_lot(homes) & (homes["bldgarea"] > 0), "bldgarea"].median()


def build_features(pluto_record, sale_date, past_sales: pd.DataFrame) -> dict:
    """One lot's PLUTO 24v2 record + a sale date + past eligible sales -> the 8 features.

    past_sales needs: zipcode, date, bldgarea, unitsres, numbldgs.
    """
    def fact(column):
        value = pluto_record[column]
        return value if value and value > 0 else MISSING  # PLUTO writes 0 or blank when unknown

    floor_area = fact("bldgarea")
    return {
        "zipcode": str(int(pluto_record["zipcode"])),
        "bldgclass": str(pluto_record["bldgclass"]),
        "bldgarea": floor_area,
        "lotarea": fact("lotarea"),
        "numfloors": fact("numfloors"),
        "age_at_sale": pd.Timestamp(sale_date).year - fact("yearbuilt"),
        "area_per_unit": floor_area / fact("unitsres"),
        "size_vs_comparison": floor_area / typical_floor_area(pluto_record["zipcode"], sale_date, past_sales),
    }
