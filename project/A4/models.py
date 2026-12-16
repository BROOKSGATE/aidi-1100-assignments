"""The models an experiment config can name, and how each is prepared and explained."""
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import MissingIndicator, SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

CATEGORIES = ["zipcode", "bldgclass"]


def sample_settings(search: dict) -> list[dict]:
    """Random search: draw every try up front, so the seed alone repeats it."""
    rng = np.random.default_rng(search["seed"])
    low, high = np.log(search["C"])
    return [{"C": float(np.exp(rng.uniform(low, high))), "l1_ratio": int(rng.choice(search["l1_ratio"]))}
            for _ in range(search["tries"])]


def logistic_regression(config: dict, tuned: dict):
    """Everything learned here (medians, scales, categories) comes from the rows passed to fit."""
    numbers = [f for f in config["features"] if f not in CATEGORIES]
    logged = [f for f in numbers if f in config["settings"]["logged"]]
    plain = [f for f in numbers if f not in logged]
    log = FunctionTransformer(np.log, feature_names_out="one-to-one")
    prepare = ColumnTransformer([
        ("zip", OneHotEncoder(handle_unknown="ignore"), ["zipcode"]),
        ("class", OneHotEncoder(handle_unknown="infrequent_if_exist",
                                min_frequency=config["settings"]["rare_class_under"]), ["bldgclass"]),
        ("log", make_pipeline(log, SimpleImputer(strategy="median"), StandardScaler()), logged),
        ("number", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), plain),
        ("missing", MissingIndicator(error_on_new=False), numbers),
    ])
    return make_pipeline(prepare, LogisticRegression(
        alpha=1 / tuned["C"], l1_ratio=tuned["l1_ratio"],  # scikit-learn 1.10 renamed 1/C to alpha
        solver="saga", max_iter=10_000, random_state=0))


def weights(model) -> dict:
    """Logistic regression weights, strongest first. Above 0 pushes towards `1`."""
    names = model[:-1].get_feature_names_out()
    w = pd.Series(model[-1].coef_[0], index=names)
    return w.reindex(w.abs().sort_values(ascending=False).index).round(4).to_dict()


MODELS = {"logistic_regression": (logistic_regression, weights)}
