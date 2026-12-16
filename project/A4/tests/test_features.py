import math

import pandas as pd
import pytest
from features import FEATURES, build_features
from helpers import sales

SALE_DATE = "2025-03-10"
HOME = {"zipcode": 11434, "bldgclass": "B2", "bldgarea": 2000, "lotarea": 2500,
        "numfloors": 2, "yearbuilt": 1950, "unitsres": 2, "numbldgs": 1}


def test_the_eight_features_for_an_ordinary_home():
    past = sales(20, "2025-01-15", bldgarea=1600)
    assert build_features(HOME, SALE_DATE, past) == {
        "zipcode": "11434", "bldgclass": "B2", "bldgarea": 2000, "lotarea": 2500, "numfloors": 2,
        "age_at_sale": 75, "area_per_unit": 1000, "size_vs_comparison": 1.25}


def test_features_come_back_in_the_listed_order():
    assert list(build_features(HOME, SALE_DATE, sales(20, "2025-01-15"))) == FEATURES


@pytest.mark.parametrize("column, value, missing", [
    ("yearbuilt", 0, ["age_at_sale"]),
    ("numfloors", None, ["numfloors"]),
    ("unitsres", 0, ["area_per_unit"]),
    ("bldgarea", 0, ["bldgarea", "area_per_unit", "size_vs_comparison"]),
])
def test_zero_or_blank_facts_become_missing(column, value, missing):
    f = build_features({**HOME, column: value}, SALE_DATE, sales(20, "2025-01-15"))
    assert [k for k, v in f.items() if isinstance(v, float) and math.isnan(v)] == missing


def test_shared_mega_lots_stay_out_of_the_size_comparison():
    past = pd.concat([sales(20, "2025-01-15", bldgarea=1600),
                      sales(30, "2025-01-15", bldgarea=1_600_000, unitsres=1887, numbldgs=1861)])
    assert build_features(HOME, SALE_DATE, past)["size_vs_comparison"] == 1.25


def test_no_normal_comparison_homes_means_no_size_comparison():
    past = sales(30, "2025-01-15", bldgarea=1_600_000, unitsres=1887, numbldgs=1861)
    assert math.isnan(build_features(HOME, SALE_DATE, past)["size_vs_comparison"])


def test_sales_on_or_after_the_sale_date_change_nothing():
    past = sales(20, "2025-01-15", bldgarea=1600)
    later = pd.concat([past, sales(50, "2025-03-10", bldgarea=9000), sales(50, "2025-08-01", bldgarea=9000)])
    assert build_features(HOME, SALE_DATE, later) == build_features(HOME, SALE_DATE, past)
