from sklearn.preprocessing import LabelEncoder
import joblib

# Sample categories (must match training data)
sex = ["male", "female"]
smoker = ["yes", "no"]
region = ["northeast", "northwest", "southeast", "southwest"]

# Create encoders
le_sex = LabelEncoder()
le_smoker = LabelEncoder()
le_region = LabelEncoder()

le_sex.fit(sex)
le_smoker.fit(smoker)
le_region.fit(region)

# Save properly
joblib.dump({
    "sex": le_sex,
    "smoker": le_smoker,
    "region": le_region
}, "encoders.pkl")

print("✅ encoders.pkl created successfully")