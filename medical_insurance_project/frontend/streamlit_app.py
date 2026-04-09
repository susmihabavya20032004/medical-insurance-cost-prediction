import streamlit as st
import sys
import os

# -------- PATH FIX --------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database.db import create_table
create_table()

# -------- PAGE CONFIG --------
st.set_page_config(page_title="MediShield AI", layout="wide")

# -------- SESSION --------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.switch_page("pages/1_Login.py")

# -------- SIDEBAR --------
with st.sidebar:

    # BRAND
    st.markdown("## 🛡 MediShield AI")
    st.caption("AI Healthcare Platform")

    st.markdown("---")

    # NAVIGATION
    st.page_link("streamlit_app.py", label="🏠 Dashboard")
    st.page_link("pages/2_Cost_Prediction.py", label="📊 Cost Prediction")
    st.page_link("pages/1_Cost_Breakdown.py", label="📉 Cost Breakdown")
    st.page_link("pages/3_Patient_Data.py", label="📁 Patient Data")
    st.page_link("pages/4_Policy_Comparison.py", label="📑 Policies")

    # ADMIN ONLY
    if st.session_state.get("role") == "admin":
        st.page_link("pages/7_Admin_Panel.py", label="⚙️ Admin Panel")

    st.markdown("---")

    # USER INFO
    st.markdown(f"👤 **{st.session_state.get('username', 'User')}**")
    st.markdown(f"🔐 Role: `{st.session_state.get('role', 'user')}`")

    # LOGOUT
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.clear()
        st.switch_page("pages/1_Login.py")

# -------- CSS --------
st.markdown("""
<style>

/* SIDEBAR STYLE */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a, #1e293b);
    padding: 20px 10px;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

/* NAV LINKS */
[data-testid="stSidebarNav"] a {
    margin: 6px 8px;
    padding: 10px 14px;
    border-radius: 10px;
}

/* HOVER */
[data-testid="stSidebarNav"] a:hover {
    background: rgba(99,102,241,0.2);
}

/* ACTIVE */
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: linear-gradient(135deg,#6366f1,#3b82f6);
    color: white !important;
}

/* BUTTON */
.stButton > button {
    background: linear-gradient(135deg,#ef4444,#dc2626);
    color: white;
    border-radius: 10px;
    font-weight: 600;
}

/* MAIN BG */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(160deg,#e8f4ff,#dbeafe,#ede9fe);
}

/* REMOVE HEADER */
header, #MainMenu, footer {
    display: none !important;
}

</style>
""", unsafe_allow_html=True)

# -------- DASHBOARD --------
st.title("🏥 Dashboard")
st.success(f"Welcome {st.session_state.get('username')} 👋")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Policies", "12")

with col2:
    st.metric("Predictions", "28")

with col3:
    st.metric("Savings", "₹45K")