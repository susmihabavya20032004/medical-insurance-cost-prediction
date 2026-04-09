import streamlit as st
import sys
import os

# -------- PATH FIX --------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database.db import login_user, add_user, admin_exists, update_password

# -------- PAGE CONFIG --------
st.set_page_config(
    page_title="MediShield AI – Auth",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------- SESSION STATE --------
if "theme" not in st.session_state:
    st.session_state.theme = "light"
if "auth_tab" not in st.session_state:
    st.session_state.auth_tab = "login"

# -------- THEME VARS --------
DARK = st.session_state.theme == "dark"

BG       = "linear-gradient(135deg,#060d1f 0%,#0a1628 50%,#0d1f3c 100%)" if DARK else "linear-gradient(160deg,#e8f4ff 0%,#dbeafe 40%,#ede9fe 100%)"
CARD_BG  = "rgba(10,20,45,0.88)"    if DARK else "rgba(255,255,255,0.96)"
TEXT     = "#e2e8f0"                if DARK else "#0f172a"
SUBTEXT  = "#94a3b8"                if DARK else "#64748b"
BORDER   = "rgba(99,179,237,0.2)"   if DARK else "rgba(99,102,241,0.15)"
INPUT_BG = "rgba(255,255,255,0.05)" if DARK else "#f8faff"
INPUT_BD = "#6366f1"                if DARK else "#c7d2fe"
SHADOW   = "0 32px 80px rgba(99,102,241,0.4)" if DARK else "0 32px 80px rgba(99,102,241,0.18)"
ACCENT   = "#6366f1"
ACCENT2  = "#3b82f6"

# -------- MASTER CSS --------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Sora:wght@400;600;700;800&display=swap');

*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

/* ═══════════════════════════════════════
   NUCLEAR WHITEBOX REMOVAL
   ═══════════════════════════════════════ */
header,
[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stToolbarActions"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
[data-testid="stAppToolbar"],
[data-testid="stDeployButton"],
.stApp > header,
.stAppToolbar,
.stDeployButton,
#stDecoration,
#MainMenu,
footer,
div[class*="StatusWidget"],
div[class*="Toolbar"],
div[class*="toolbar"] {{
    display: none !important;
    height: 0 !important;
    min-height: 0 !important;
    max-height: 0 !important;
    overflow: hidden !important;
    visibility: hidden !important;
    opacity: 0 !important;
    pointer-events: none !important;
    padding: 0 !important;
    margin: 0 !important;
    border: none !important;
    background: transparent !important;
    box-shadow: none !important;
}}
.stApp {{
    margin-top: 0 !important;
    padding-top: 0 !important;
}}
[data-testid="stSidebar"],
section[data-testid="stSidebar"] {{
    display: none !important;
}}

/* ═══════════════════════════════════════
   BACKGROUND & FONTS
   ═══════════════════════════════════════ */
[data-testid="stAppViewContainer"] {{
    background: {BG} !important;
    min-height: 100vh;
    font-family: 'DM Sans', sans-serif;
}}
[data-testid="stAppViewContainer"] * {{
    color: {TEXT};
}}

/* ═══════════════════════════════════════
   ZERO TOP PADDING EVERYWHERE
   ═══════════════════════════════════════ */
.main,
.block-container,
[data-testid="stAppViewBlockContainer"],
.appview-container .main .block-container {{
    padding-top: 0 !important;
    margin-top: 0 !important;
}}
.block-container {{
    padding: 0.5rem 2rem 2rem 2rem !important;
    max-width: 1400px !important;
}}

/* ═══════════════════════════════════════
   AUTH CARD
   ═══════════════════════════════════════ */
.auth-card {{
    background: {CARD_BG};
    backdrop-filter: blur(32px);
    -webkit-backdrop-filter: blur(32px);
    border: 1px solid {BORDER};
    border-radius: 28px;
    padding: 38px 42px 42px 42px;
    box-shadow: {SHADOW};
    margin-top: 10px;
    animation: slideUp 0.55s cubic-bezier(.22,.68,0,1.2) both;
}}
@keyframes slideUp {{
    from {{ opacity:0; transform:translateY(30px) scale(0.97); }}
    to   {{ opacity:1; transform:translateY(0) scale(1); }}
}}

/* ═══════════════════════════════════════
   BRAND
   ═══════════════════════════════════════ */
.brand-wrap {{
    text-align: center;
    margin-bottom: 28px;
}}
.brand-icon {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 64px; height: 64px;
    background: linear-gradient(135deg, {ACCENT}, {ACCENT2});
    border-radius: 20px;
    font-size: 30px;
    margin-bottom: 14px;
    box-shadow: 0 12px 32px rgba(99,102,241,0.45);
    animation: iconBounce 0.7s cubic-bezier(.22,.68,0,1.4) 0.15s both;
}}
@keyframes iconBounce {{
    from {{ opacity:0; transform:scale(0.4) rotate(-10deg); }}
    to   {{ opacity:1; transform:scale(1) rotate(0deg); }}
}}
.brand-title {{
    font-family: 'Sora', sans-serif;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -0.8px;
    margin-bottom: 6px;
    background: linear-gradient(135deg, {ACCENT}, {ACCENT2});
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}}
.brand-sub {{
    font-size: 13px;
    color: {SUBTEXT} !important;
    font-weight: 400;
}}

/* ═══════════════════════════════════════
   DIVIDER
   ═══════════════════════════════════════ */
.section-divider {{
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 2px 0 22px 0;
}}
.section-divider::before,
.section-divider::after {{
    content: '';
    flex: 1;
    height: 1px;
    background: {BORDER};
}}
.section-divider span {{
    font-size: 11px;
    font-weight: 700;
    color: {SUBTEXT} !important;
    text-transform: uppercase;
    letter-spacing: 1.6px;
    padding: 4px 14px;
    border: 1px solid {BORDER};
    border-radius: 20px;
}}

/* ═══════════════════════════════════════
   STREAMLIT TABS — REDESIGNED
   ═══════════════════════════════════════ */
.stTabs [data-baseweb="tab-list"] {{
    background: {'rgba(255,255,255,0.04)' if DARK else 'rgba(99,102,241,0.06)'} !important;
    border-radius: 16px !important;
    padding: 5px !important;
    border: 1px solid {BORDER} !important;
    gap: 4px !important;
    margin-bottom: 24px !important;
}}
.stTabs [data-baseweb="tab"] {{
    border-radius: 12px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    color: {SUBTEXT} !important;
    padding: 9px 20px !important;
    border: none !important;
    background: transparent !important;
    transition: all 0.2s ease !important;
}}
.stTabs [aria-selected="true"] {{
    background: linear-gradient(135deg, {ACCENT}, {ACCENT2}) !important;
    color: white !important;
    box-shadow: 0 4px 18px rgba(99,102,241,0.42) !important;
}}
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] {{
    display: none !important;
}}

/* ═══════════════════════════════════════
   INPUTS
   ═══════════════════════════════════════ */
div[data-testid="stTextInput"] > div > div > input {{
    background: {INPUT_BG} !important;
    border: 1.5px solid {INPUT_BD} !important;
    border-radius: 14px !important;
    padding: 13px 16px !important;
    font-size: 14px !important;
    color: {TEXT} !important;
    font-family: 'DM Sans', sans-serif !important;
    transition: all 0.2s ease !important;
}}
div[data-testid="stTextInput"] > div > div > input:focus {{
    border-color: {ACCENT} !important;
    box-shadow: 0 0 0 4px rgba(99,102,241,0.14) !important;
    outline: none !important;
}}
div[data-testid="stTextInput"] > div > div > input::placeholder {{
    color: {'rgba(148,163,184,0.45)' if DARK else 'rgba(100,116,139,0.4)'} !important;
}}
div[data-testid="stTextInput"] label {{
    font-size: 13px !important;
    font-weight: 600 !important;
    color: {TEXT} !important;
    font-family: 'DM Sans', sans-serif !important;
    margin-bottom: 4px !important;
}}
div[data-testid="stTextInput"] > div > div {{
    border: none !important;
    box-shadow: none !important;
}}

/* ═══════════════════════════════════════
   BUTTONS
   ═══════════════════════════════════════ */
div[data-testid="stButton"] > button {{
    border-radius: 14px !important;
    height: 50px !important;
    font-weight: 700 !important;
    font-size: 14.5px !important;
    font-family: 'DM Sans', sans-serif !important;
    background: linear-gradient(135deg, {ACCENT} 0%, {ACCENT2} 100%) !important;
    color: white !important;
    border: none !important;
    letter-spacing: 0.3px !important;
    transition: all 0.22s ease !important;
    box-shadow: 0 6px 22px rgba(99,102,241,0.38) !important;
}}
div[data-testid="stButton"] > button:hover {{
    background: linear-gradient(135deg, #4f46e5 0%, #2563eb 100%) !important;
    box-shadow: 0 10px 30px rgba(99,102,241,0.55) !important;
    transform: translateY(-2px) !important;
}}
div[data-testid="stButton"] > button:active {{
    transform: translateY(0px) !important;
}}

/* ═══════════════════════════════════════
   ALERTS
   ═══════════════════════════════════════ */
div[data-testid="stAlert"] {{
    border-radius: 14px !important;
    font-size: 13px !important;
    font-family: 'DM Sans', sans-serif !important;
}}

/* ═══════════════════════════════════════
   COLUMN GAP
   ═══════════════════════════════════════ */
[data-testid="stHorizontalBlock"] {{
    gap: 32px !important;
    align-items: flex-start !important;
}}
</style>
""", unsafe_allow_html=True)

# -------- THEME TOGGLE --------
t1, t2 = st.columns([11, 1])
with t2:
    icon = "🌙" if st.session_state.theme == "light" else "☀️"
    if st.button(icon, key="theme_toggle"):
        st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"
        st.rerun()

# -------- IMAGE PATH --------
image_path = os.path.join(BASE_DIR, "static", "login_banner.jpg")

# -------- LAYOUT --------
col_img, col_form = st.columns([1.1, 1])

# ══════════════════════════════════════
#  LEFT — HERO PANEL
# ══════════════════════════════════════
with col_img:
    if os.path.exists(image_path):
        st.markdown("""
        <div style="border-radius:28px;overflow:hidden;margin-top:10px;">
        """, unsafe_allow_html=True)
        st.image(image_path, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        chips = ["🤖 AI Predictions", "📊 Cost Analysis", "🔒 Secure & Private", "💊 Policy Compare", "⚡ Instant Claims"]
        badges = [
            ("🏆", "50K+ Users",    "Trust us daily"),
            ("⭐", "4.9 Rating",    "App store score"),
            ("🔐", "256-bit SSL",   "Bank-grade security"),
            ("🌐", "24/7 Support",  "Always available"),
        ]
        badge_html = "".join(f"""
        <div style="background:rgba(255,255,255,0.09);backdrop-filter:blur(10px);
                    border:1px solid rgba(255,255,255,0.16);border-radius:18px;
                    padding:18px 14px;text-align:center;">
            <div style="font-size:24px;margin-bottom:7px;">{ic}</div>
            <div style="color:white;font-size:13px;font-weight:700;
                        font-family:'DM Sans',sans-serif;margin-bottom:3px;">{lb}</div>
            <div style="color:rgba(255,255,255,0.52);font-size:11px;
                        font-family:'DM Sans',sans-serif;">{sb}</div>
        </div>
        """ for ic, lb, sb in badges)

        chip_html = "".join(f"""
        <span style="background:rgba(255,255,255,0.13);backdrop-filter:blur(8px);
                     border:1px solid rgba(255,255,255,0.22);border-radius:22px;
                     padding:7px 15px;font-size:12px;font-weight:600;color:white;
                     font-family:'DM Sans',sans-serif;">{c}</span>
        """ for c in chips)

        st.markdown(f"""
        <div style="
            background: linear-gradient(145deg,#1e1b4b 0%,#312e81 30%,#1d4ed8 65%,#0ea5e9 100%);
            border-radius:28px; min-height:600px;
            display:flex; flex-direction:column;
            align-items:center; justify-content:center;
            padding:48px 36px; position:relative; overflow:hidden; margin-top:10px;
        ">
            <div style="position:absolute;top:-90px;right:-90px;width:300px;height:300px;
                        background:radial-gradient(circle,rgba(99,102,241,0.35) 0%,transparent 70%);
                        border-radius:50%;"></div>
            <div style="position:absolute;bottom:-70px;left:-70px;width:240px;height:240px;
                        background:radial-gradient(circle,rgba(14,165,233,0.28) 0%,transparent 70%);
                        border-radius:50%;"></div>
            <div style="font-size:82px;margin-bottom:20px;
                        filter:drop-shadow(0 8px 28px rgba(0,0,0,0.38));">🛡️</div>
            <h2 style="font-family:'Sora',sans-serif;color:white;font-size:34px;
                       font-weight:800;text-align:center;margin-bottom:12px;
                       letter-spacing:-1px;text-shadow:0 4px 20px rgba(0,0,0,0.3);">
                MediShield AI
            </h2>
            <p style="color:rgba(255,255,255,0.7);font-size:15px;text-align:center;
                      max-width:300px;line-height:1.75;font-family:'DM Sans',sans-serif;
                      margin-bottom:6px;">
                Your intelligent healthcare insurance companion — powered by AI.
            </p>
            <div style="width:56px;height:3px;background:rgba(255,255,255,0.28);
                        border-radius:4px;margin:22px 0;"></div>
            <div style="display:flex;gap:9px;flex-wrap:wrap;justify-content:center;margin-bottom:28px;">
                {chip_html}
            </div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;width:100%;max-width:340px;">
                {badge_html}
            </div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════
#  RIGHT — AUTH CARD
# ══════════════════════════════════════
with col_form:
    # st.markdown('<div class="auth-card">', unsafe_allow_html=True)

    # Brand
    st.markdown(f"""
    <div class="brand-wrap">
        <div class="brand-icon">🛡️</div>
        <div class="brand-title">InsureIQ</div>
        <div class="brand-sub">Intelligent Healthcare Insurance Platform</div>
    </div>
    """, unsafe_allow_html=True)

    # ── TABS ──────────────────────────────────────
    tab_login, tab_signup, tab_reset = st.tabs(["🔐  Login", "📝  Sign Up", "🔑  Reset"])

    # LOGIN
    with tab_login:
        st.markdown('<div style="height:6px"></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="section-divider"><span>Sign in to your account</span></div>', unsafe_allow_html=True)

        email    = st.text_input("Email address", placeholder="you@example.com",  key="l_email")
        password = st.text_input("Password", type="password",
                                  placeholder="Enter your password",               key="l_pass")
        st.markdown('<div style="height:10px"></div>', unsafe_allow_html=True)

        if st.button("Sign In →", use_container_width=True, key="btn_login"):
            if not email or not password:
                st.warning("⚠️ Please fill in all fields.")
            else:
                user = login_user(email, password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.username  = user[1]
                    st.session_state.role      = user[4]
                    st.success("✅ Welcome back! Redirecting…")
                    if user[4] == "admin":
                        st.switch_page("pages/7_Admin_Panel.py")
                    else:
                        st.switch_page("streamlit_app.py")
                else:
                    st.error("❌ Invalid credentials. Please try again.")

        st.markdown(f"""
        <div style="text-align:center;margin-top:16px;font-size:13px;color:{SUBTEXT};">
            Forgot your password?
            <strong style="color:{ACCENT};"> Use the Reset tab ↑</strong>
        </div>
        """, unsafe_allow_html=True)

    # SIGN UP
    with tab_signup:
        st.markdown('<div style="height:6px"></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="section-divider"><span>Create a new account</span></div>', unsafe_allow_html=True)

        username   = st.text_input("Username",              placeholder="Choose a username",           key="s_user")
        email      = st.text_input("Email address",         placeholder="you@example.com",             key="s_email")
        password   = st.text_input("Password", type="password", placeholder="Minimum 6 characters",   key="s_pass")
        admin_code = st.text_input("Admin Code (optional)", type="password",
                                    placeholder="Leave blank for a regular account",                   key="s_admin")
        st.markdown('<div style="height:10px"></div>', unsafe_allow_html=True)

        if st.button("🚀 Create Account", use_container_width=True, key="btn_signup"):
            if not username or not email or not password:
                st.warning("⚠️ Please fill in all required fields.")
            elif len(password) < 6:
                st.warning("⚠️ Password must be at least 6 characters.")
            else:
                role = "user"
                if admin_code == "admin123":
                    if admin_exists():
                        st.error("❌ An admin account already exists.")
                        st.stop()
                    role = "admin"
                if add_user(username, email, password, role):
                    st.success("✅ Account created! Please log in.")
                else:
                    st.error("❌ Email already registered. Try logging in.")

    # RESET
    with tab_reset:
        st.markdown('<div style="height:6px"></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="section-divider"><span>Reset your password</span></div>', unsafe_allow_html=True)

        email            = st.text_input("Registered Email",   placeholder="you@example.com",    key="r_email")
        new_password     = st.text_input("New Password",       type="password",
                                          placeholder="Enter new password",                        key="r_pass")
        confirm_password = st.text_input("Confirm Password",   type="password",
                                          placeholder="Re-enter new password",                     key="r_conf")
        st.markdown('<div style="height:10px"></div>', unsafe_allow_html=True)

        if st.button("🔄 Update Password", use_container_width=True, key="btn_reset"):
            if not email:
                st.warning("⚠️ Please enter your registered email.")
            elif not new_password or not confirm_password:
                st.warning("⚠️ Please fill in both password fields.")
            elif new_password != confirm_password:
                st.error("❌ Passwords do not match.")
            elif len(new_password) < 6:
                st.warning("⚠️ Password must be at least 6 characters.")
            else:
                update_password(email, new_password)
                st.success("✅ Password updated! You can now log in.")

    st.markdown('</div>', unsafe_allow_html=True)  # close .auth-card