from pathlib import Path

import joblib
import pandas as pd
from django.conf import settings
from django.views.generic import FormView

from .forms import PredictForm

MODEL_PATH = Path(settings.BASE_DIR) / "models"

model = joblib.load(MODEL_PATH / "model.pkl")
MEDIANS = joblib.load(MODEL_PATH / "feature_medians.pkl")
scaler = joblib.load(MODEL_PATH / "scaler.pkl")
screen_range = joblib.load(MODEL_PATH / "screen_time_range.pkl")


def safe(value, key):
    try:
        return float(value)
    except (TypeError, ValueError):
        return MEDIANS[key]


FEATURE_ORDER = list(model.feature_names_in_)
SCALED_COLUMNS = [
    "age",
    "daily_social_media_hours",
    "sleep_hours",
    "screen_time_before_sleep",
    "physical_activity",
]


def get_feature(form, key):
    value = form.cleaned_data.get(key)
    if value is None:
        return MEDIANS[key]
    if isinstance(value, bool):
        return int(value)
    return float(value)


class PredictView(FormView):
    template_name = "predictor/predict.html"
    form_class = PredictForm

    def form_valid(self, form):

        features = {f: get_feature(form, f) for f in FEATURE_ORDER}

        features["total_screen_time"] = (
            features["daily_social_media_hours"] + features["screen_time_before_sleep"]
        )

        features["sleep_deficit"] = 8 - features["sleep_hours"]

        features["screen_sleep_ratio"] = (
            features["screen_time_before_sleep"] / features["sleep_hours"]
            if features["sleep_hours"] != 0
            else 0
        )

        features["mental_burden"] = (
            features["stress_level"]
            + features["anxiety_level"]
            + features["addiction_level"]
        )

        features["activity_screen_ratio"] = (
            features["physical_activity"] / features["total_screen_time"]
            if features["total_screen_time"] != 0
            else 0
        )

        social_scaled = features["social_interaction_level"] / 2

        screen_time_scaled = (
            (features["total_screen_time"] - screen_range["min"])
            / (screen_range["max"] - screen_range["min"])
            if screen_range["max"] != screen_range["min"]
            else 0
        )

        features["social_vs_digital"] = social_scaled - screen_time_scaled

        df = pd.DataFrame([features])
        df = df[FEATURE_ORDER]
        df[SCALED_COLUMNS] = scaler.transform(df[SCALED_COLUMNS])

        proba = model.predict_proba(df)[0]
        prediction = model.predict(df)[0]

        print("Expected:", model.feature_names_in_)
        print("Actual:", df.columns.tolist())

        return self.render_to_response(
            {
                "prob_0": float(proba[0]),
                "prob_1": float(proba[1]),
                "prob_0_show": round(float(proba[0] * 100), 2),
                "prob_1_show": round(float(proba[1] * 100), 2),
                "prediction": prediction,
                "form": form,
            }
        )
