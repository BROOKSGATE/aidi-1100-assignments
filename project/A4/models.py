"""The models an experiment config can name, and how each is prepared and explained."""
import numpy as np
import pandas as pd
from catboost import CatBoostClassifier, Pool
from sklearn.compose import ColumnTransformer
from sklearn.impute import MissingIndicator, SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

CATEGORIES = ["zipcode", "bldgclass"]


def log_uniform(rng, limits) -> float:
    """Draw between two limits so that 0.01-0.1 is as likely as 0.1-1."""
    low, high = np.log(limits)
    return float(np.exp(rng.uniform(low, high)))


def draw_logistic(rng, search: dict) -> dict:
    return {"C": log_uniform(rng, search["C"]), "l1_ratio": int(rng.choice(search["l1_ratio"]))}


def draw_catboost(rng, search: dict) -> dict:
    return {"iterations": round(log_uniform(rng, search["iterations"])),
            "learning_rate": log_uniform(rng, search["learning_rate"]),
            "depth": int(rng.choice(search["depth"])),
            "l2_leaf_reg": log_uniform(rng, search["l2_leaf_reg"])}


def sample_settings(config: dict) -> list[dict]:
    """Random search: draw every try up front, so the seed alone repeats it."""
    search, draw = config["search"], MODELS[config["model"]]["draw"]
    rng = np.random.default_rng(search["seed"])
    return [draw(rng, search) for _ in range(search["tries"])]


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


def catboost(config: dict, tuned: dict):
    """Takes ZIP and building class as text and leaves blanks blank, so nothing is prepared."""
    return CatBoostClassifier(cat_features=[f for f in CATEGORIES if f in config["features"]],
                              random_seed=config["settings"]["random_seed"], thread_count=4,
                              allow_writing_files=False, verbose=0, **tuned)


def strongest_first(values, names) -> dict:
    w = pd.Series(values, index=names)
    return w.reindex(w.abs().sort_values(ascending=False).index).round(4).to_dict()


def weights(model, rows) -> dict:
    """Logistic regression weights, strongest first. Above 0 pushes towards `1`."""
    return strongest_first(model[-1].coef_[0], model[:-1].get_feature_names_out())


def shap_sizes(model, rows) -> dict:
    """How far each feature moves a prediction on average (SHAP), and CatBoost's own importance."""
    shap = model.get_feature_importance(Pool(rows, cat_features=model.get_cat_feature_indices()), type="ShapValues")
    return {"mean_abs_shap": strongest_first(np.abs(shap[:, :-1]).mean(axis=0), rows.columns),
            "catboost_importance": strongest_first(model.get_feature_importance(), rows.columns)}


MODELS = {
    "logistic_regression": {"build": logistic_regression, "draw": draw_logistic, "explain": weights},
    "catboost": {"build": catboost, "draw": draw_catboost, "explain": shap_sizes},
}
