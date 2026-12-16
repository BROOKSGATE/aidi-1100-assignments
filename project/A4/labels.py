"""Above-median label: did this home sell above its comparison median?"""
import pandas as pd

from features import comparison_sales

MIN_COMPARISON_SALES = 20


def label_sale(price, zipcode, sale_date, past_sales: pd.DataFrame) -> dict:
    prices = comparison_sales(zipcode, sale_date, past_sales)["price"]
    median = prices.median()
    label = int(price > median) if len(prices) >= MIN_COMPARISON_SALES else None
    return {"n_comparison_sales": len(prices), "comparison_median": median, "label": label}
