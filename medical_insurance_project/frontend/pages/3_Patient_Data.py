import streamlit as st
import os
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Patient Details", layout="wide", page_icon="🧑‍⚕️")

# -------- LOGIN PROTECTION --------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠ Please login first")
    st.switch_page("streamlit_app.py")
    st.stop()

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
        ("0_Dashboard.py",        "🏠", "Dashboard"),
        ("1_Patient_Details.py",  "🧑‍⚕️", "Patient Details"),
        ("2_Cost_Prediction.py",  "💰", "Cost Prediction"),
        ("1_Cost_Breakdown.py",   "📊", "Cost Breakdown"),
        ("3_Policy_Comparison.py","🏥", "Policy Compare"),
    ]

    for page, icon, label in nav_items:
        active = "Patient_Details" in page
        bg = "linear-gradient(90deg,#2563eb,#3b82f6)" if active else "transparent"
        color = "white" if active else "#374151"
        weight = "700" if active else "500"
        st.markdown(f"""
        <a href='/{page}' target='_self' style='text-decoration:none;'>
        <div style='display:flex;align-items:center;gap:12px;padding:11px 16px;border-radius:10px;
                    background:{bg};color:{color};font-weight:{weight};font-size:14px;margin-bottom:5px;
                    cursor:pointer;'>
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

.form-section {
    background: white;
    border-radius: 20px;
    padding: 28px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05), 0 8px 30px rgba(0,0,0,0.05);
    border: 1px solid #e2e8f0;
    margin-bottom: 20px;
}

.right-panel {
    background: white;
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05), 0 8px 30px rgba(0,0,0,0.05);
    border: 1px solid #e2e8f0;
    margin-bottom: 20px;
}

.insight-card {
    display: flex;
    gap: 14px;
    padding: 14px 16px;
    border-radius: 12px;
    margin-bottom: 10px;
    border: 1px solid #e2e8f0;
    align-items: flex-start;
}

.section-label {
    font-size: 12px;
    font-weight: 700;
    color: #2563eb;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 16px;
}

label { font-size: 14px !important; font-weight: 600 !important; color: #374151 !important; }

.stButton > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    height: 50px !important;
    background: linear-gradient(135deg, #2563eb, #3b82f6) !important;
    color: white !important;
    border: none !important;
    box-shadow: 0 4px 15px rgba(37,99,235,0.35) !important;
    transition: all 0.2s !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(37,99,235,0.45) !important;
}

div[data-testid="stSuccess"] {
    background: #f0fdf4 !important;
    border: 1px solid #bbf7d0 !important;
    border-radius: 12px !important;
    color: #15803d !important;
}

div[data-testid="stInfo"] {
    background: #eff6ff !important;
    border: 1px solid #bfdbfe !important;
    border-radius: 12px !important;
    color: #1d4ed8 !important;
}

.stRadio label { font-size:14px !important; }
</style>
""", unsafe_allow_html=True)

# -------- HEADER --------
col_h1, col_h2 = st.columns([6, 1])
with col_h1:
    st.markdown("""
    <div style='margin-bottom:8px;'>
        <div style='font-size:13px;color:#64748b;font-weight:600;letter-spacing:1px;text-transform:uppercase;'>Health Profile</div>
        <h1 style='font-size:32px;font-weight:800;color:#1e3a5f;margin:4px 0 0 0;'>
            🧑‍⚕️ Patient Details
        </h1>
        <p style='color:#64748b;margin-top:6px;font-size:15px;'>
            Provide accurate health information for personalized insurance insights
        </p>
    </div>""", unsafe_allow_html=True)

with col_h2:
    if st.button("⬅ Back"):
        st.switch_page("pages/0_Dashboard.py")

st.info("💡 Your information is used only for generating personalized insurance estimates and is kept secure.")

st.markdown("<br>", unsafe_allow_html=True)

# -------- LAYOUT --------
left, right = st.columns([1.3, 1])

# -------- INPUT FORM --------
with left:
    st.markdown('<div class="form-section">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">👤 Personal Information</div>', unsafe_allow_html=True)

    age = st.number_input("Age", 18, 80, 30)
    sex = st.radio("Gender", ["Male", "Female"], horizontal=True)

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="form-section">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">📏 Body Metrics</div>', unsafe_allow_html=True)

    colH, colW = st.columns(2)
    with colH:
        height = st.number_input("Height (cm)", 100, 220, 170)
    with colW:
        weight = st.number_input("Weight (kg)", 30, 150, 70)

    bmi = weight / ((height / 100) ** 2)
    bmi_r = round(bmi, 2)

    if bmi < 18.5:
        bmi_color = "#f59e0b"; bmi_tag = "Underweight"; bmi_bar = 20
    elif bmi < 25:
        bmi_color = "#10b981"; bmi_tag = "Normal Weight"; bmi_bar = 45
    elif bmi < 30:
        bmi_color = "#f59e0b"; bmi_tag = "Overweight"; bmi_bar = 70
    else:
        bmi_color = "#ef4444"; bmi_tag = "Obese"; bmi_bar = 90

    st.markdown(f"""
    <div style='background:#f8fafc;border:1px solid #e2e8f0;border-radius:14px;padding:18px;margin:10px 0;'>
        <div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;'>
            <span style='font-weight:700;color:#374151;'>⚖️ BMI Score</span>
            <span style='background:{bmi_color};color:white;font-size:11px;font-weight:700;
                         padding:4px 12px;border-radius:20px;'>{bmi_tag}</span>
        </div>
        <div style='font-size:36px;font-weight:800;color:#1e3a5f;margin-bottom:10px;'>{bmi_r}</div>
        <div style='background:#e2e8f0;border-radius:10px;height:8px;'>
            <div style='background:{bmi_color};width:{bmi_bar}%;height:8px;border-radius:10px;
                        transition:width 0.5s;'></div>
        </div>
        <div style='display:flex;justify-content:space-between;font-size:11px;color:#94a3b8;margin-top:6px;'>
            <span>Underweight</span><span>Normal</span><span>Overweight</span><span>Obese</span>
        </div>
    </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="form-section">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">🏥 Lifestyle Factors</div>', unsafe_allow_html=True)

    colA, colB = st.columns(2)
    with colA:
        children = st.number_input("Number of Children", 0, 5)
    with colB:
        smoker = st.radio("Smoker", ["Yes", "No"], horizontal=True)

    region = st.selectbox("Region", ["Southwest", "Southeast", "Northwest", "Northeast"])

    st.markdown('</div>', unsafe_allow_html=True)

    save_btn = st.button("💾 Save & Continue to Cost Prediction →", use_container_width=True)

# -------- RIGHT PANEL --------
with right:
    st.markdown('<div class="right-panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">📊 Live Health Summary</div>', unsafe_allow_html=True)

    m1, m2 = st.columns(2)
    m1.markdown(f"""
    <div style='background:#eff6ff;border-radius:12px;padding:14px;text-align:center;border:1px solid #bfdbfe;'>
        <div style='font-size:11px;color:#2563eb;font-weight:700;'>AGE</div>
        <div style='font-size:28px;font-weight:800;color:#1e3a5f;'>{age}</div>
    </div>""", unsafe_allow_html=True)

    m2.markdown(f"""
    <div style='background:#f0fdf4;border-radius:12px;padding:14px;text-align:center;border:1px solid #bbf7d0;'>
        <div style='font-size:11px;color:#15803d;font-weight:700;'>BMI</div>
        <div style='font-size:28px;font-weight:800;color:#1e3a5f;'>{bmi_r}</div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Radar / Bar chart
    risk_factor = 50 if smoker == "Yes" else 5
    chart_df = pd.DataFrame({
        "Metric": ["BMI Index", "Age Factor", "Lifestyle Risk", "Family Size"],
        "Value": [min(bmi * 2, 100), min(age, 100), risk_factor, children * 15]
    })

    fig = go.Figure(go.Bar(
        x=chart_df["Value"],
        y=chart_df["Metric"],
        orientation='h',
        marker=dict(
            color=["#3b82f6", "#10b981", "#f59e0b", "#8b5cf6"],
            line=dict(width=0)
        ),
        text=[f"{v:.0f}" for v in chart_df["Value"]],
        textposition='outside'
    ))

    fig.update_layout(
        height=220,
        margin=dict(l=0, r=40, t=10, b=0),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, showticklabels=False, range=[0, 120]),
        yaxis=dict(showgrid=False),
        font=dict(family='Plus Jakarta Sans', size=12)
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # -------- AI INSIGHTS --------
    st.markdown('<div class="right-panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-label">🤖 AI Health Insights</div>', unsafe_allow_html=True)

    insights = []
    if bmi > 30:
        insights.append(("⚠️", "#fef3c7", "#92400e", "High BMI Detected", "Elevated risk of cardiovascular disease. Consider a structured weight management plan."))
    elif bmi < 18.5:
        insights.append(("⚠️", "#fef3c7", "#92400e", "Low BMI Detected", "Nutritional improvement recommended. Consult a dietitian."))
    else:
        insights.append(("✅", "#f0fdf4", "#15803d", "Healthy BMI", "Your BMI is in the ideal range. Keep up the healthy lifestyle!"))

    if smoker == "Yes":
        insights.append(("🚫", "#fef2f2", "#991b1b", "Smoking Risk Factor", "Smoking significantly increases insurance costs. Quitting can lower your premium by up to 40%."))
    else:
        insights.append(("✅", "#f0fdf4", "#15803d", "Non-Smoker Benefit", "Non-smokers qualify for lower premium rates. Great advantage!"))

    if age > 50:
        insights.append(("🩺", "#eff6ff", "#1d4ed8", "Age Consideration", "Regular health screenings are recommended for your age group."))

    if children >= 3:
        insights.append(("💡", "#faf5ff", "#6b21a8", "Family Coverage Tip", "Consider a family floater plan for better coverage at lower costs."))

    for icon, bg, color, title, msg in insights:
        st.markdown(f"""
        <div style='display:flex;gap:12px;padding:14px;background:{bg};border-radius:12px;
                    margin-bottom:10px;border:1px solid rgba(0,0,0,0.06);'>
            <span style='font-size:20px;'>{icon}</span>
            <div>
                <div style='font-weight:700;color:{color};font-size:13px;'>{title}</div>
                <div style='color:#4b5563;font-size:13px;margin-top:3px;line-height:1.5;'>{msg}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# -------- SAVE --------
if save_btn:
    st.session_state.patient_data = {
        "age": age, "sex": sex, "bmi": bmi,
        "children": children, "smoker": smoker, "region": region
    }
    st.success("✅ Patient data saved successfully! Redirecting to Cost Prediction...")
    st.switch_page("pages/2_Cost_Prediction.py")