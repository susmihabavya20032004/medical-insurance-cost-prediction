import pandas as pd
import xgboost as xgb
import pickle
import os

# -------- PATH SETUP --------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

data_path = os.path.join(BASE_DIR, "../data/medical_insurance_200k_dataset.csv")

if not os.path.exists(data_path):
    raise FileNotFoundError(f"❌ Dataset not found at: {data_path}")

# -------- LOAD DATA --------
df = pd.read_csv(data_path)

# -------- ENCODING --------
df['sex'] = df['sex'].map({'male': 1, 'female': 0})
df['smoker'] = df['smoker'].map({'yes': 1, 'no': 0})
df = pd.get_dummies(df, columns=['region'], drop_first=True)

# -------- FEATURE ENGINEERING --------
df['bmi_squared'] = df['bmi'] ** 2
df['age_bmi'] = df['age'] * df['bmi']
df['bmi_smoker'] = df['bmi'] * df['smoker']

# -------- FEATURES --------
feature_cols = [
    'age', 'sex', 'bmi', 'children', 'smoker',
    'region_northwest', 'region_southeast', 'region_southwest',
    'bmi_squared', 'age_bmi', 'bmi_smoker'
]

X = df[feature_cols]
y = df['charges']

# -------- MODEL --------
model = xgb.XGBRegressor(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=4,
    random_state=42
)

model.fit(X, y)

# -------- SAVE MODEL --------
model_path = os.path.join(BASE_DIR, "model.pkl")

with open(model_path, "wb") as f:
    pickle.dump((model, feature_cols), f)

print("✅ Model trained successfully")
print("📁 Saved at:", model_path)