"""
MediShield AI — Sidebar Component
===================================
File location : frontend/ui/sidebar.py

HOW TO USE — add these lines near the top of every page (after imports):
──────────────────────────────────────────────────────────────────────────
For pages inside  frontend/pages/*.py :

    import sys, os
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    from ui.sidebar import render_sidebar
    render_sidebar()

For frontend/streamlit_app.py (already in frontend/):

    from ui.sidebar import render_sidebar
    render_sidebar()
──────────────────────────────────────────────────────────────────────────

Add to these files:
  frontend/streamlit_app.py
  frontend/pages/0_Dashboard.py
  frontend/pages/1_Cost_Breakdown.py
  frontend/pages/2_Cost_Prediction.py
  frontend/pages/3_Patient_Data.py
  frontend/pages/4_Policy_Comparison.py
  frontend/pages/6_Model_Evaluation.py
  frontend/pages/7_Admin_Panel.py

DO NOT add to: 1_Login.py, 2_Signup.py, 3_Forgot_Password.py
"""

import streamlit as st


# ─────────────────────────────────────────────────────────────────────────────
#  NAV REGISTRY  —  paths are relative to frontend/ folder
# ─────────────────────────────────────────────────────────────────────────────
MAIN_NAV = [
    {"icon": "🏠", "label": "Dashboard",        "file": "streamlit_app.py"},
    {"icon": "💰", "label": "Cost Breakdown",    "file": "pages/1_Cost_Breakdown.py"},
    {"icon": "🔮", "label": "Cost Prediction",   "file": "pages/2_Cost_Prediction.py"},
    {"icon": "🧬", "label": "Patient Data",      "file": "pages/3_Patient_Data.py"},
    {"icon": "📋", "label": "Policy Comparison", "file": "pages/4_Policy_Comparison.py"},
    {"icon": "📊", "label": "Model Evaluation",  "file": "pages/6_Model_Evaluation.py"},
]

ADMIN_NAV = [
    {"icon": "🛡️", "label": "Admin Panel", "file": "pages/7_Admin_Panel.py"},
]


# ─────────────────────────────────────────────────────────────────────────────
def render_sidebar():
    """Call this at the top of every authenticated page."""

    if not st.session_state.get("logged_in", False):
        return

    username      = st.session_state.get("username", "User")
    role          = st.session_state.get("role", "user")
    is_admin      = role == "admin"
    role_label    = "Administrator" if is_admin else "Member"
    avatar_letter = username[0].upper() if username else "U"
    role_color    = "#f59e0b" if is_admin else "#6366f1"

    # ── CSS ──────────────────────────────────────────────────────────────────
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@700;800&family=DM+Sans:wght@400;500;600;700&display=swap');

/* ═══ SIDEBAR SHELL ═══ */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #07090f 0%, #0b1020 55%, #070b14 100%) !important;
    border-right: 1px solid rgba(99,102,241,0.13) !important;
    min-width: 260px !important;
    max-width: 260px !important;
    box-shadow: 6px 0 32px rgba(0,0,0,0.5) !important;
}
[data-testid="stSidebarContent"],
[data-testid="stSidebar"] > div:first-child {
    padding: 0 !important;
    background: transparent !important;
}

/* ═══ HIDE STREAMLIT DEFAULT NAV ═══ */
[data-testid="stSidebarNav"] {
    display: none !important;
}

/* ═══ ALL SIDEBAR BUTTONS ═══ */
[data-testid="stSidebar"] div[data-testid="stButton"] > button {
    background: transparent !important;
    border: none !important;
    border-radius: 11px !important;
    color: rgba(148,163,184,0.68) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13.5px !important;
    font-weight: 500 !important;
    height: 44px !important;
    text-align: left !important;
    justify-content: flex-start !important;
    padding: 0 14px !important;
    width: 100% !important;
    transition: background 0.15s ease, color 0.15s ease !important;
    box-shadow: none !important;
    letter-spacing: 0 !important;
    margin: 0 !important;
}
[data-testid="stSidebar"] div[data-testid="stButton"] > button:hover {
    background: rgba(99,102,241,0.14) !important;
    color: #c7d2fe !important;
    transform: none !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] div[data-testid="stButton"] > button:focus:not(:active) {
    box-shadow: none !important;
    outline: none !important;
    border: none !important;
}
[data-testid="stSidebar"] div[data-testid="stButton"] > button:active {
    background: rgba(99,102,241,0.22) !important;
    color: #a5b4fc !important;
    transform: none !important;
    box-shadow: none !important;
}

/* ═══ LOGOUT BUTTON OVERRIDE ═══ */
[data-testid="stSidebar"] div[data-testid="stButton"]:last-of-type > button {
    color: rgba(252,165,165,0.65) !important;
    border: 1px solid rgba(239,68,68,0.15) !important;
}
[data-testid="stSidebar"] div[data-testid="stButton"]:last-of-type > button:hover {
    background: rgba(239,68,68,0.11) !important;
    color: #fca5a5 !important;
    border-color: rgba(239,68,68,0.3) !important;
}

/* ═══ COLLAPSE / TOGGLE BUTTON ═══ */
[data-testid="stSidebarCollapseButton"] button,
[data-testid="collapsedControl"] button {
    background: rgba(99,102,241,0.15) !important;
    border: 1px solid rgba(99,102,241,0.28) !important;
    border-radius: 10px !important;
    color: #a5b4fc !important;
    transition: all 0.18s ease !important;
}
[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="collapsedControl"] button:hover {
    background: rgba(99,102,241,0.3) !important;
    box-shadow: 0 0 16px rgba(99,102,241,0.35) !important;
}
</style>
""", unsafe_allow_html=True)

    with st.sidebar:

        # ── BRAND HEADER ──────────────────────────────────────────────────────
        st.markdown("""
<div style="
    padding: 24px 18px 16px 18px;
    border-bottom: 1px solid rgba(99,102,241,0.1);
">
    <div style="display:flex; align-items:center; gap:12px;">
        <div style="
            width:46px; height:46px; flex-shrink:0;
            background: linear-gradient(135deg,#6366f1 0%,#3b82f6 100%);
            border-radius:15px;
            display:flex; align-items:center; justify-content:center;
            font-size:22px;
            box-shadow: 0 6px 22px rgba(99,102,241,0.5);
        ">🛡️</div>
        <div>
            <div style="
                font-family:'Sora',sans-serif;
                font-size:16px; font-weight:800;
                letter-spacing:-0.5px;
                background:linear-gradient(135deg,#a5b4fc,#60a5fa);
                -webkit-background-clip:text;
                -webkit-text-fill-color:transparent;
                background-clip:text;
                line-height:1.2;
            ">MediShield AI</div>
            <div style="
                font-family:'DM Sans',sans-serif;
                font-size:10px; font-weight:500;
                color:rgba(148,163,184,0.38);
                letter-spacing:0.5px;
                margin-top:2px;
            ">Healthcare Intelligence</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

        # ── MAIN MENU LABEL ───────────────────────────────────────────────────
        st.markdown("""
<div style="
    padding: 14px 18px 5px 18px;
    font-family:'DM Sans',sans-serif;
    font-size:9.5px; font-weight:700;
    color:rgba(148,163,184,0.28);
    letter-spacing:2px;
    text-transform:uppercase;
">Main Menu</div>
""", unsafe_allow_html=True)

        # ── MAIN NAV ──────────────────────────────────────────────────────────
        for item in MAIN_NAV:
            if st.button(
                f"{item['icon']}  {item['label']}",
                key=f"nav_{item['label']}",
                use_container_width=True
            ):
                st.switch_page(item["file"])

        # ── ADMIN SECTION (admins only) ───────────────────────────────────────
        if is_admin:
            st.markdown("""
<div style="height:1px; background:rgba(99,102,241,0.1); margin:10px 14px;"></div>
<div style="
    padding: 8px 18px 5px 18px;
    font-family:'DM Sans',sans-serif;
    font-size:9.5px; font-weight:700;
    color:rgba(251,191,36,0.4);
    letter-spacing:2px;
    text-transform:uppercase;
">Admin</div>
""", unsafe_allow_html=True)
            for item in ADMIN_NAV:
                if st.button(
                    f"{item['icon']}  {item['label']}",
                    key=f"nav_{item['label']}",
                    use_container_width=True
                ):
                    st.switch_page(item["file"])

        # ── DIVIDER ───────────────────────────────────────────────────────────
        st.markdown("""
<div style="height:1px; background:rgba(99,102,241,0.1); margin:12px 14px 8px 14px;"></div>
""", unsafe_allow_html=True)

        # ── USER CARD ─────────────────────────────────────────────────────────
        st.markdown(f"""
<div style="
    margin: 0 12px 10px 12px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(99,102,241,0.14);
    border-radius: 14px;
    padding: 12px 13px;
    display: flex;
    align-items: center;
    gap: 11px;
">
    <div style="
        width:38px; height:38px; flex-shrink:0;
        background: linear-gradient(135deg,#6366f1,#3b82f6);
        border-radius:50%;
        display:flex; align-items:center; justify-content:center;
        font-family:'Sora',sans-serif;
        font-size:16px; font-weight:800;
        color:white;
        box-shadow: 0 4px 14px rgba(99,102,241,0.4);
    ">{avatar_letter}</div>
    <div style="flex:1; min-width:0;">
        <div style="
            font-family:'DM Sans',sans-serif;
            font-size:13.5px; font-weight:600;
            color:#e2e8f0;
            white-space:nowrap; overflow:hidden; text-overflow:ellipsis;
        ">{username}</div>
        <div style="
            display:inline-block;
            margin-top:3px;
            background:{role_color}22;
            border:1px solid {role_color}44;
            border-radius:6px;
            padding:1px 8px;
            font-family:'DM Sans',sans-serif;
            font-size:10.5px; font-weight:600;
            color:{role_color};
            letter-spacing:0.3px;
        ">{role_label}</div>
    </div>
    <div style="
        width:8px; height:8px; flex-shrink:0;
        background:#22c55e;
        border-radius:50%;
        box-shadow:0 0 0 3px rgba(34,197,94,0.2);
    "></div>
</div>
""", unsafe_allow_html=True)

        # ── LOGOUT ────────────────────────────────────────────────────────────
        if st.button("⎋  Sign Out", key="sidebar_logout", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.switch_page("pages/1_Login.py")

        # ── FOOTER ────────────────────────────────────────────────────────────
        st.markdown("""
<div style="
    padding: 16px 18px 12px 18px;
    font-family:'DM Sans',sans-serif;
    font-size:10px;
    color:rgba(148,163,184,0.18);
    text-align:center;
">MediShield AI © 2026</div>
""", unsafe_allow_html=True)