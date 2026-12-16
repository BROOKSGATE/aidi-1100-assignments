import pandas as pd
from helpers import sales
from labels import label_sale

SALE_DATE = "2025-03-10"


def test_price_above_the_comparison_median_is_1():
    result = label_sale(600_000, 11434, SALE_DATE, sales(20, "2025-03-09"))
    assert result == {"n_comparison_sales": 20, "comparison_median": 500_000, "label": 1}


def test_price_equal_to_the_median_is_0():
    assert label_sale(500_000, 11434, SALE_DATE, sales(20, "2025-03-09"))["label"] == 0


def test_window_is_the_12_months_ending_the_day_before():
    past = pd.concat([
        sales(20, "2024-10-01"),
        sales(1, "2025-03-09"),   # the day before: counts
        sales(1, "2024-03-10"),   # exactly 12 months before: counts
        sales(5, "2025-03-10"),   # same day: doesn't count
        sales(5, "2025-03-11"),   # later: doesn't count
        sales(5, "2024-03-09"),   # over 12 months before: doesn't count
        sales(5, "2025-03-09", zipcode=11435),  # another ZIP: doesn't count
    ])
    assert label_sale(600_000, 11434, SALE_DATE, past)["n_comparison_sales"] == 22


def test_fewer_than_20_comparison_sales_gets_no_label():
    assert label_sale(600_000, 11434, SALE_DATE, sales(19, "2025-03-09"))["label"] is None
    assert label_sale(600_000, 11434, SALE_DATE, sales(20, "2025-03-09"))["label"] == 1
