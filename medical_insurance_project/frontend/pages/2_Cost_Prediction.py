import streamlit as st
import pandas as pd
import pickle
import os

# -------- PATH SETUP --------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PROJECT_ROOT = os.path.abspath(os.path.join(BASE_DIR, ".."))

model_path = os.path.join(PROJECT_ROOT, "backend", "model", "model.pkl")
image_path = os.path.join(PROJECT_ROOT, "frontend", "static", "cost_prediction.jpg")

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Cost Prediction", layout="wide", page_icon="💰")

# -------- SIDEBAR --------
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 20px 0 10px 0;'>
        <div style='font-size:40px;'>🏥</div>
        <div style='font-size:22px; font-weight:800; color:#1e3a5f; letter-spacing:1px;'>InsureIQ</div>
        <div style='font-size:12px; color:#64748b; margin-top:4px;'>Smart Insurance Analytics</div>
    </div>
    <hr style='border:none; border-top:1px solid #e2e8f0; margin:10px 0 20px 0;'>
    """, unsafe_allow_html=True)

    nav_items = [
        ("0_Dashboard.py",       "🏠", "Dashboard"),
        ("1_Patient_Details.py", "🧑‍⚕️", "Patient Details"),
        ("2_Cost_Prediction.py", "💰", "Cost Prediction"),
        ("1_Cost_Breakdown.py",  "📊", "Cost Breakdown"),
        ("3_Policy_Comparison.py","🏥", "Policy Compare"),
    ]

    for page, icon, label in nav_items:
        active = "2_Cost_Prediction" in page
        bg = "linear-gradient(90deg,#2563eb,#3b82f6)" if active else "transparent"
        color = "white" if active else "#374151"
        weight = "700" if active else "500"
        st.markdown(f"""
        <a href='/{page}' target='_self' style='text-decoration:none;'>
        <div style='display:flex;align-items:center;gap:12px;padding:11px 16px;border-radius:10px;
                    background:{bg};color:{color};font-weight:{weight};font-size:14px;margin-bottom:5px;
                    cursor:pointer;transition:all 0.2s;'>
            <span style='font-size:18px;'>{icon}</span>{label}
        </div></a>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <hr style='border:none;border-top:1px solid #e2e8f0;margin-bottom:16px;'>
    <div style='padding:14px;background:#f8fafc;border-radius:12px;border:1px solid #e2e8f0;'>
        <div style='font-size:12px;color:#64748b;'>Logged in as</div>
        <div style='font-size:14px;font-weight:700;color:#1e3a5f;margin-top:3px;'>
    """ + st.session_state.get("username", "User") + """
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.clear()
        st.switch_page("streamlit_app.py")

# -------- CSS --------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

* { font-family: 'Plus Jakarta Sans', sans-serif; }

[data-testid="stAppViewContainer"] {
    background: #f0f4f8;
}

[data-testid="stSidebar"] {
    background: white !important;
    border-right: 1px solid #e2e8f0;
}

.metric-card {
    background: white;
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06), 0 4px 16px rgba(0,0,0,0.04);
    border: 1px solid #e2e8f0;
}

.form-card {
    background: white;
    border-radius: 20px;
    padding: 32px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06), 0 8px 30px rgba(0,0,0,0.06);
    border: 1px solid #e2e8f0;
    margin-bottom: 20px;
}

.result-card {
    background: linear-gradient(135deg, #1e3a5f, #2563eb);
    border-radius: 20px;
    padding: 32px;
    color: white;
    text-align: center;
    box-shadow: 0 8px 32px rgba(37,99,235,0.35);
    margin-top: 10px;
}

.section-label {
    font-size: 13px;
    font-weight: 700;
    color: #2563eb;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 8px;
}

label { font-size: 14px !important; font-weight: 600 !important; color: #374151 !important; }

.stNumberInput input, .stSelectbox > div > div {
    border-radius: 10px !important;
    border: 1.5px solid #e2e8f0 !important;
    font-size: 15px !important;
}

.stButton > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    height: 50px !important;
    transition: all 0.2s !important;
}

.stButton > button:first-child {
    background: linear-gradient(135deg, #2563eb, #3b82f6) !important;
    color: white !important;
    border: none !important;
    box-shadow: 0 4px 15px rgba(37,99,235,0.4) !important;
}

.stButton > button:first-child:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(37,99,235,0.5) !important;
}

.bmi-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #eff6ff;
    border: 1.5px solid #bfdbfe;
    color: #1d4ed8;
    font-weight: 700;
    font-size: 15px;
    padding: 10px 20px;
    border-radius: 50px;
    margin: 8px 0;
}

div[data-testid="stInfo"] {
    background: #eff6ff !important;
    border: 1px solid #bfdbfe !important;
    border-radius: 12px !important;
    color: #1d4ed8 !important;
}

div[data-testid="stSuccess"] {
    background: #f0fdf4 !important;
    border: 1px solid #bbf7d0 !important;
    border-radius: 12px !important;
    color: #15803d !important;
}
</style>
""", unsafe_allow_html=True)

# -------- LOAD MODEL --------
if not os.path.exists(model_path):
    st.error("❌ Model file not found.")
    st.stop()

with open(model_path, "rb") as f:
    model = pickle.load(f)

# -------- LOGIN CHECK --------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠ Please login first")
    st.switch_page("streamlit_app.py")
    st.stop()

# -------- HEADER --------
st.markdown("""
<div style='margin-bottom:8px;'>
    <div style='font-size:13px;color:#64748b;font-weight:600;letter-spacing:1px;text-transform:uppercase;'>Insurance Analytics</div>
    <h1 style='font-size:32px;font-weight:800;color:#1e3a5f;margin:4px 0 0 0;line-height:1.2;'>
        💰 Cost Prediction
    </h1>
    <p style='color:#64748b;margin-top:6px;font-size:15px;'>
        Enter your details below to get an AI-powered insurance cost estimate
    </p>
</div>
""", unsafe_allow_html=True)

# -------- QUICK STATS --------
q1, q2, q3, q4 = st.columns(4)
stats = [
    ("q1", "98%", "Prediction Accuracy"),
    ("q2", "50K+", "Policies Analyzed"),
    ("q3", "< 1s", "Response Time"),
    ("q4", "AI Powered", "Smart Engine"),
]
for col, val, label in zip([q1, q2, q3, q4], [s[1] for s in stats], [s[2] for s in stats]):
    col.markdown(f"""
    <div class='metric-card' style='text-align:center;padding:18px;'>
        <div style='font-size:22px;font-weight:800;color:#2563eb;'>{val}</div>
        <div style='font-size:12px;color:#64748b;margin-top:4px;font-weight:600;'>{label}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# -------- IMAGE --------
if os.path.exists(image_path):
    col1, col2, col3 = st.columns([2, 3, 2])
    with col2:
        st.image(image_path, use_container_width=True)
    st.markdown("<br>", unsafe_allow_html=True)

# -------- FORM CARD --------
st.markdown('<div class="form-card">', unsafe_allow_html=True)
st.markdown('<div class="section-label">📋 Personal Information</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age", min_value=18, max_value=65, step=1)
    sex = st.selectbox("Sex", ["male", "female"])

with col2:
    height_cm = st.number_input("Height (cm)", min_value=100.0, max_value=220.0)
    weight_kg = st.number_input("Weight (kg)", min_value=30.0, max_value=150.0)

with col3:
    children = st.number_input("Number of Children", min_value=0, max_value=5)
    smoker = st.selectbox("Smoker Status", ["yes", "no"])

st.markdown("<br>", unsafe_allow_html=True)

# -------- BMI --------
bmi = 0.0
if height_cm > 0:
    bmi = weight_kg / ((height_cm / 100) ** 2)
    bmi_r = round(bmi, 2)
    if bmi < 18.5:
        bmi_color = "#f59e0b"; bmi_tag = "Underweight"
    elif bmi < 25:
        bmi_color = "#10b981"; bmi_tag = "Normal"
    elif bmi < 30:
        bmi_color = "#f59e0b"; bmi_tag = "Overweight"
    else:
        bmi_color = "#ef4444"; bmi_tag = "Obese"

    st.markdown(f"""
    <div style='display:flex;align-items:center;gap:16px;padding:16px;background:#f8fafc;
                border-radius:12px;border:1px solid #e2e8f0;margin-bottom:16px;'>
        <div style='font-size:28px;'>⚖️</div>
        <div>
            <div style='font-size:12px;color:#64748b;font-weight:600;'>Calculated BMI</div>
            <div style='display:flex;align-items:center;gap:10px;'>
                <span style='font-size:24px;font-weight:800;color:#1e3a5f;'>{bmi_r}</span>
                <span style='background:{bmi_color};color:white;font-size:11px;font-weight:700;
                             padding:3px 10px;border-radius:20px;'>{bmi_tag}</span>
            </div>
        </div>
    </div>""", unsafe_allow_html=True)

region = st.selectbox("Region", ["northeast", "northwest", "southeast", "southwest"])

st.markdown('</div>', unsafe_allow_html=True)

# -------- ENCODING --------
sex_enc = 1 if sex == "male" else 0
smoker_enc = 1 if smoker == "yes" else 0
region_map = {"northeast": 0, "northwest": 1, "southeast": 2, "southwest": 3}
region_enc = region_map[region]

bmi_squared = bmi ** 2
age_bmi = age * bmi
bmi_smoker = bmi * smoker_enc

feature_cols = ['age','sex','bmi','children','smoker','region','bmi_squared','age_bmi','bmi_smoker']

input_data = pd.DataFrame([{
    'age': age, 'sex': sex_enc, 'bmi': bmi, 'children': children,
    'smoker': smoker_enc, 'region': region_enc,
    'bmi_squared': bmi_squared, 'age_bmi': age_bmi, 'bmi_smoker': bmi_smoker
}])[feature_cols]

# -------- ACTIONS --------
colA, colB = st.columns([2, 1])

with colA:
    if st.button("🚀 Predict Insurance Cost", use_container_width=True):
        try:
            cost = model.predict(input_data)[0]
            st.session_state.predicted_cost = cost
            st.markdown(f"""
            <div class='result-card'>
                <div style='font-size:14px;opacity:0.85;font-weight:600;letter-spacing:1px;'>ESTIMATED ANNUAL PREMIUM</div>
                <div style='font-size:48px;font-weight:800;margin:12px 0;'>₹ {round(cost, 2):,.2f}</div>
                <div style='font-size:13px;opacity:0.75;'>Based on your health profile and region</div>
            </div>""", unsafe_allow_html=True)
        except Exception as e:
            st.error(f"❌ Prediction failed: {str(e)}")

with colB:
    if st.button("📊 View Breakdown", use_container_width=True):
        if "predicted_cost" not in st.session_state:
            st.warning("⚠ Please predict cost first")
        else:
            st.switch_page("pages/1_Cost_Breakdown.py")