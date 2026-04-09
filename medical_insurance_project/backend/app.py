from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
import os
import joblib
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

from xgboost import XGBRegressor

app = Flask(__name__)

# -------- PATHS --------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "medical_insurance_200k_dataset.csv")

MODEL_DIR = os.path.join(BASE_DIR, "model")
MODEL_PATH = os.path.join(MODEL_DIR, "model.pkl")
ENCODER_PATH = os.path.join(MODEL_DIR, "encoders.pkl")
PLOT_PATH = os.path.join(BASE_DIR, "model_accuracy_plot.png")

# ==================================================
# FEATURE ENGINEERING
# ==================================================
def build_features(df):
    f = df[["age", "sex", "bmi", "children", "smoker", "region"]].copy()

    # 🔥 Important features (boost accuracy)
    f["bmi_squared"] = f["bmi"] ** 2
    f["age_bmi"] = f["age"] * f["bmi"]
    f["bmi_smoker"] = f["bmi"] * f["smoker"]

    return f

# ==================================================
# TRAIN MODEL (HIGH ACCURACY + NO OVERFIT)
# ==================================================
def train_model():
    df = pd.read_csv(DATA_PATH)

    # -------- ENCODING --------
    le_sex = LabelEncoder()
    le_smoker = LabelEncoder()
    le_region = LabelEncoder()

    df["sex"] = le_sex.fit_transform(df["sex"])
    df["smoker"] = le_smoker.fit_transform(df["smoker"])
    df["region"] = le_region.fit_transform(df["region"])

    X = build_features(df)
    y = df["charges"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # -------- MODELS (TUNED) --------
    rf = RandomForestRegressor(
        n_estimators=150,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42
    )

    gb = GradientBoostingRegressor(
        n_estimators=150,
        max_depth=5,
        learning_rate=0.08,
        random_state=42
    )

    xgb = XGBRegressor(
        n_estimators=200,
        max_depth=5,
        learning_rate=0.08,
        subsample=0.8,
        colsample_bytree=0.8,
        reg_alpha=1,
        reg_lambda=1,
        random_state=42
    )

    models = {
        "Random Forest": rf,
        "Gradient Boosting": gb,
        "XGBoost": xgb
    }

    best_model = None
    best_score = -1
    best_pred = None

    # -------- TRAIN --------
    for name, model in models.items():
        model.fit(X_train, y_train)

        train_pred = model.predict(X_train)
        test_pred = model.predict(X_test)

        train_r2 = r2_score(y_train, train_pred)
        test_r2 = r2_score(y_test, test_pred)

        print(f"{name} Train R2: {train_r2:.4f}")
        print(f"{name} Test  R2: {test_r2:.4f}")

        # 🔥 Overfitting check
        if train_r2 - test_r2 > 0.1:
            print(f"⚠️ {name} Overfitting detected")

        if test_r2 > best_score:
            best_score = test_r2
            best_model = model
            best_pred = test_pred

    # -------- PLOT --------
    plt.figure(figsize=(6, 6))
    plt.scatter(y_test, best_pred, alpha=0.5)
    plt.plot([y_test.min(), y_test.max()],
             [y_test.min(), y_test.max()], 'r--')

    plt.xlabel("Actual")
    plt.ylabel("Predicted")
    plt.title(f"Best Model R2: {best_score:.4f}")

    plt.savefig(PLOT_PATH)
    plt.close()

    print("Model evaluation plot saved:", PLOT_PATH)

    # -------- SAVE --------
    os.makedirs(MODEL_DIR, exist_ok=True)

    joblib.dump(best_model, MODEL_PATH)
    joblib.dump({
        "sex": le_sex,
        "smoker": le_smoker,
        "region": le_region
    }, ENCODER_PATH)

    return best_model, {
        "sex": le_sex,
        "smoker": le_smoker,
        "region": le_region
    }

# ==================================================
# TRAIN EVERY RUN (FOR YOUR REQUIREMENT)
# ==================================================
model, encoders = train_model()

# ==================================================
# API FEATURE BUILD
# ==================================================
def build_input(data):
    df = pd.DataFrame([data])

    df["sex"] = encoders["sex"].transform(df["sex"])
    df["smoker"] = encoders["smoker"].transform(df["smoker"])
    df["region"] = encoders["region"].transform(df["region"])

    return build_features(df)

# ==================================================
# ROUTES
# ==================================================
@app.route("/")
def home():
    return {"message": "API Running"}

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    features = build_input(data)

    pred = model.predict(features)[0]

    return {"predicted_cost": float(pred)}

# ==================================================
# RUN
# ==================================================
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)