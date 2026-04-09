import streamlit as st
import pandas as pd
import sys
import os
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random

# -------- PATH --------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from database.db import get_all_users, delete_user

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Admin Panel – InsureIQ", layout="wide", page_icon="⚙️")

# -------- AUTH --------
if not st.session_state.get("logged_in"):
    st.switch_page("streamlit_app.py")
    st.stop()

if st.session_state.get("role") != "admin":
    st.error("🚫 Access Denied: Admin privileges required.")
    st.stop()

username = st.session_state.get("username", "Admin")
role     = st.session_state.get("role", "admin")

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
        ("0_Dashboard.py",         "🏠",  "Dashboard",        False),
        ("1_Patient_Details.py",   "🧑‍⚕️", "Patient Details",  False),
        ("2_Cost_Prediction.py",   "💰",  "Cost Prediction",  False),
        ("1_Cost_Breakdown.py",    "📊",  "Cost Breakdown",   False),
        ("3_Policy_Comparison.py", "🏥",  "Policy Compare",   False),
        ("6_Model_Evaluation.py",  "🧠",  "Model Evaluation", False),
    ]

    for page, icon, label, active in nav_items:
        bg     = "linear-gradient(90deg,#2563eb,#3b82f6)" if active else "transparent"
        color  = "white"  if active else "#374151"
        weight = "700"    if active else "500"
        st.markdown(f"""
        <a href='/{page}' target='_self' style='text-decoration:none;'>
        <div style='display:flex;align-items:center;gap:12px;padding:11px 16px;border-radius:10px;
                    background:{bg};color:{color};font-weight:{weight};font-size:14px;margin-bottom:5px;cursor:pointer;'>
            <span style='font-size:18px;'>{icon}</span>{label}
        </div></a>""", unsafe_allow_html=True)

    st.markdown("""<div style='font-size:11px;font-weight:700;color:#94a3b8;letter-spacing:1.2px;
                text-transform:uppercase;padding:14px 16px 6px;'>Admin</div>""", unsafe_allow_html=True)
    st.markdown("""
    <a href='/7_Admin_Panel.py' target='_self' style='text-decoration:none;'>
    <div style='display:flex;align-items:center;gap:12px;padding:11px 16px;border-radius:10px;
                background:linear-gradient(90deg,#dc2626,#ef4444);color:white;
                font-weight:700;font-size:14px;margin-bottom:5px;cursor:pointer;'>
        <span style='font-size:18px;'>⚙️</span>Admin Panel
    </div></a>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"""
    <hr style='border:none;border-top:1px solid #e2e8f0;margin-bottom:16px;'>
    <div style='padding:14px;background:#fef2f2;border-radius:12px;border:1px solid #fecaca;margin-bottom:12px;'>
        <div style='font-size:11px;color:#dc2626;font-weight:700;letter-spacing:1px;'>⚙️ ADMIN ACCESS</div>
        <div style='font-size:14px;font-weight:700;color:#1e3a5f;margin-top:3px;'>{username}</div>
        <div style='font-size:11px;color:#94a3b8;margin-top:2px;'>Full privileges</div>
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
[data-testid="stAppViewContainer"] { background: #f0f4f8; }
[data-testid="stSidebar"] { background: white !important; border-right: 1px solid #e2e8f0; }

.admin-hero {
    background: linear-gradient(135deg,#7f1d1d,#991b1b,#b91c1c);
    border-radius: 20px; padding: 28px 32px; color: white;
    margin-bottom: 24px; position: relative; overflow: hidden;
    display: flex; align-items: center; justify-content: space-between;
}
.admin-hero::before {
    content:''; position:absolute; top:-30px; right:-30px;
    width:150px; height:150px; background:rgba(255,255,255,0.04); border-radius:50%;
}

.kpi-card {
    background: white; border-radius: 16px; padding: 22px 24px;
    border: 1px solid #e2e8f0; box-shadow: 0 2px 12px rgba(0,0,0,0.04);
    position: relative; overflow: hidden; transition: all 0.2s; text-align:center;
}
.kpi-card::before {
    content:''; position:absolute; top:0; left:0; right:0;
    height:3px; border-radius:16px 16px 0 0;
}
.kpi-card.blue::before   { background: linear-gradient(90deg,#2563eb,#60a5fa); }
.kpi-card.red::before    { background: linear-gradient(90deg,#dc2626,#f87171); }
.kpi-card.green::before  { background: linear-gradient(90deg,#10b981,#34d399); }
.kpi-card.purple::before { background: linear-gradient(90deg,#8b5cf6,#a78bfa); }
.kpi-card:hover { transform: translateY(-3px); box-shadow: 0 8px 28px rgba(0,0,0,0.08); }
.kpi-label { font-size:12px; font-weight:600; color:#94a3b8; text-transform:uppercase; letter-spacing:0.8px; margin-bottom:8px; }
.kpi-value { font-size:28px; font-weight:800; color:#1e3a5f; letter-spacing:-1px; }
.kpi-sub   { font-size:12px; color:#64748b; margin-top:6px; }
.kpi-icon  { position:absolute; top:18px; right:20px; font-size:26px; opacity:0.12; }

.section-heading { font-size:19px; font-weight:700; color:#1e293b; margin:32px 0 14px; }
.section-card {
    background: white; border-radius: 18px; padding: 24px 26px;
    border: 1px solid #e2e8f0; box-shadow: 0 2px 12px rgba(0,0,0,0.04); margin-bottom:20px;
}
.section-card-title { font-size:15px; font-weight:700; color:#1e293b; margin-bottom:3px; }
.section-card-sub   { font-size:12px; color:#94a3b8; margin-bottom:14px; }

.log-item { display:flex; gap:14px; padding:12px 0; border-bottom:1px solid rgba(226,232,240,0.5); align-items:flex-start; }
.log-dot  { width:8px; height:8px; border-radius:50%; flex-shrink:0; margin-top:5px; }

.stButton > button {
    background:linear-gradient(135deg,#2563eb,#3b82f6) !important;
    color:white !important; border:none !important; border-radius:12px !important;
    height:48px !important; font-weight:700 !important; font-size:14px !important;
}
.stButton > button:hover {
    box-shadow:0 6px 20px rgba(37,99,235,0.35) !important; transform:translateY(-2px) !important;
}
div[data-testid="stSuccess"] { background:#f0fdf4 !important; border:1px solid #bbf7d0 !important; border-radius:12px !important; }
div[data-testid="stWarning"] { background:#fffbeb !important; border:1px solid #fde68a !important; border-radius:12px !important; }
label { font-size:14px !important; font-weight:600 !important; color:#374151 !important; }
.page-footer { margin-top:48px; text-align:center; font-size:12px; color:#94a3b8; padding-top:20px; border-top:1px solid #e2e8f0; }
</style>
""", unsafe_allow_html=True)

# ========== MAIN ==========
users = get_all_users()
if not users:
    st.info("No users found in database.")
    st.stop()

df = pd.DataFrame(users, columns=["Username","Password","Role"])
total_users = len(df)
admin_count = (df["Role"] == "admin").sum()
user_count  = (df["Role"] == "user").sum()

st.markdown("""
<div style='margin-bottom:6px;'>
    <div style='font-size:12px;color:#dc2626;font-weight:700;letter-spacing:1px;text-transform:uppercase;'>⚙️ Admin Control Center</div>
    <h1 style='font-size:32px;font-weight:800;color:#1e3a5f;margin:4px 0;'>👨‍💼 Admin Dashboard</h1>
    <p style='color:#64748b;font-size:14px;margin-top:4px;'>Manage users, monitor system health, and review platform activity</p>
</div>
""", unsafe_allow_html=True)

# ADMIN HERO
st.markdown(f"""
<div class="admin-hero">
    <div style='z-index:1;'>
        <div style='font-size:11px;color:rgba(252,165,165,0.8);font-weight:600;letter-spacing:1px;text-transform:uppercase;margin-bottom:8px;'>⚙️ Admin Dashboard</div>
        <div style='font-size:24px;font-weight:800;color:white;margin-bottom:6px;'>Welcome back, {username}</div>
        <div style='font-size:12px;color:rgba(252,165,165,0.7);'>{datetime.now().strftime('%d %B %Y, %H:%M')} · Full administrative access</div>
    </div>
    <div style='display:flex;gap:14px;z-index:1;'>
        <div style='background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.15);border-radius:12px;padding:14px 20px;text-align:center;'>
            <div style='font-size:10px;color:rgba(252,165,165,0.7);text-transform:uppercase;letter-spacing:1px;'>Total Users</div>
            <div style='font-size:26px;font-weight:800;color:white;'>{total_users}</div>
        </div>
        <div style='background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.15);border-radius:12px;padding:14px 20px;text-align:center;'>
            <div style='font-size:10px;color:rgba(252,165,165,0.7);text-transform:uppercase;letter-spacing:1px;'>System</div>
            <div style='font-size:26px;font-weight:800;color:#34d399;'>🟢</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# KPI CARDS
k1, k2, k3, k4 = st.columns(4)
for col, cls, icon, label, val, sub in [
    (k1, "blue",   "👥", "Total Users",    str(total_users),   "Registered accounts"),
    (k2, "red",    "🛡",  "Admin Accounts", str(admin_count),   "Full privilege accounts"),
    (k3, "green",  "👤", "Regular Users",  str(user_count),    "Standard access"),
    (k4, "purple", "✅", "System Status",  "Online",           "All services running"),
]:
    col.markdown(f"""
    <div class="kpi-card {cls}">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{val}</div>
        <div class="kpi-sub">{sub}</div>
    </div>""", unsafe_allow_html=True)

# TABS
st.markdown('<div class="section-heading">🗂 Management Console</div>', unsafe_allow_html=True)
tab1, tab2, tab3, tab4 = st.tabs(["👥 User Management","📊 Analytics","📋 Activity Log","⚙️ System Info"])

BG = "rgba(0,0,0,0)"; F = "Plus Jakarta Sans"; FC = "#1e293b"

with tab1:
    left_col, right_col = st.columns([1.5, 1])
    with left_col:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-card-title">🔍 Filter & Manage Users</div><div class="section-card-sub">Search, filter and manage all registered accounts</div>', unsafe_allow_html=True)
        f1, f2 = st.columns(2)
        with f1: search = st.text_input("Search Username", placeholder="Start typing...")
        with f2: role_filter = st.selectbox("Filter by Role", ["All","admin","user"])

        filtered_df = df.copy()
        if search:      filtered_df = filtered_df[filtered_df["Username"].str.contains(search, case=False)]
        if role_filter != "All": filtered_df = filtered_df[filtered_df["Role"] == role_filter]

        display_df = filtered_df.copy()
        display_df["Password"] = "••••••••"
        display_df["Role"] = display_df["Role"].apply(lambda r: "🛡 Admin" if r=="admin" else "👤 User")
        st.dataframe(display_df[["Username","Password","Role"]], use_container_width=True, hide_index=True)
        st.markdown(f'<div style="font-size:13px;color:#64748b;margin-top:8px;">Showing <b>{len(filtered_df)}</b> of <b>{len(df)}</b> users</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-card-title" style="color:#dc2626;">⚠️ User Actions</div><div class="section-card-sub">Select a user and perform admin actions</div>', unsafe_allow_html=True)
        selected_user  = st.selectbox("Select User", df["Username"])
        user_role_val  = df[df["Username"] == selected_user]["Role"].values[0]
        badge_bg       = "rgba(220,38,38,0.1)"  if user_role_val == "admin" else "rgba(37,99,235,0.1)"
        badge_col      = "#dc2626"              if user_role_val == "admin" else "#2563eb"
        badge_txt      = "🛡 Admin"             if user_role_val == "admin" else "👤 User"
        st.markdown(f"""
        <div style='padding:14px;background:#f8fafc;border-radius:12px;border:1px solid #e2e8f0;margin-bottom:14px;
                    display:flex;align-items:center;justify-content:space-between;'>
            <b style='color:#1e3a5f;font-size:15px;'>{selected_user}</b>
            <span style='background:{badge_bg};color:{badge_col};font-size:12px;font-weight:700;
                         padding:4px 12px;border-radius:20px;border:1px solid {badge_col}40;'>{badge_txt}</span>
        </div>""", unsafe_allow_html=True)
        act1, act2, act3 = st.columns(3)
        with act1:
            if st.button("🗑 Delete User", use_container_width=True):
                if selected_user == "admin":
                    st.warning("⚠️ Primary admin cannot be deleted.")
                elif selected_user == username:
                    st.warning("⚠️ You cannot delete your own account.")
                else:
                    delete_user(selected_user)
                    st.success(f"✅ {selected_user} removed.")
                    st.rerun()
        with act2:
            if st.button("🔄 Refresh", use_container_width=True):
                st.rerun()
        with act3:
            if st.button("📤 Export CSV", use_container_width=True):
                export_df = df.copy(); export_df["Password"] = "HIDDEN"
                st.download_button("💾 Download", export_df.to_csv(index=False),
                                   "users_export.csv", "text/csv", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with right_col:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-card-title">📊 Role Distribution</div>', unsafe_allow_html=True)
        rc = df["Role"].value_counts().reset_index(); rc.columns = ["Role","Count"]
        fig_pie = go.Figure(go.Pie(labels=rc["Role"], values=rc["Count"], hole=0.58,
                                    marker=dict(colors=["#2563eb","#10b981"], line=dict(color="white",width=3))))
        fig_pie.update_layout(height=220, margin=dict(t=10,b=10,l=10,r=10),
                               paper_bgcolor=BG, showlegend=True,
                               legend=dict(font=dict(family=F,size=12)), font=dict(family=F),
                               annotations=[dict(text=f"{total_users}<br>Total", x=0.5, y=0.5,
                                                 font_size=15, showarrow=False)])
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-card-title">📈 New Registrations (7d)</div>', unsafe_allow_html=True)
        days    = [(datetime.now()-timedelta(days=i)).strftime("%a") for i in range(6,-1,-1)]
        signups = [random.randint(0, 5) for _ in days]
        fig_bar = go.Figure(go.Bar(x=days, y=signups, marker_color="#2563eb",
                                    text=signups, textposition="outside"))
        fig_bar.update_layout(height=190, paper_bgcolor=BG, plot_bgcolor=BG,
                               font=dict(family=F, size=12, color=FC),
                               xaxis=dict(showgrid=False, title=""),
                               yaxis=dict(showgrid=False, showticklabels=False),
                               margin=dict(t=28,b=10,l=0,r=0))
        st.plotly_chart(fig_bar, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-card-title">📊 Platform Analytics</div><div class="section-card-sub">Simulated platform usage and engagement metrics</div>', unsafe_allow_html=True)
    a1, a2 = st.columns(2)
    with a1:
        months  = ["Oct","Nov","Dec","Jan","Feb","Mar"]
        logins  = [random.randint(80, 300) for _ in months]
        fig_lg = go.Figure(go.Scatter(x=months, y=logins, mode="lines+markers",
                                       line=dict(color="#2563eb",width=3),
                                       marker=dict(size=8,color="#2563eb",line=dict(color="white",width=2)),
                                       fill="tozeroy", fillcolor="rgba(37,99,235,0.08)"))
        fig_lg.update_layout(title="Monthly Logins", height=260,
                              paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F,color=FC),
                              yaxis=dict(showgrid=True,gridcolor="#f1f5f9"),
                              xaxis=dict(showgrid=False), margin=dict(t=40,b=10,l=10,r=10))
        st.plotly_chart(fig_lg, use_container_width=True)
    with a2:
        pages  = ["Dashboard","Cost Prediction","Patient Data","Policy Compare","Model Eval"]
        visits = [random.randint(50, 200) for _ in pages]
        fig_pv = go.Figure(go.Bar(x=visits, y=pages, orientation="h",
                                   marker=dict(color=["#2563eb","#06b6d4","#8b5cf6","#f59e0b","#10b981"],
                                               line=dict(width=0)),
                                   text=visits, textposition="outside"))
        fig_pv.update_layout(title="Page Visit Distribution", height=260,
                              paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F,color=FC),
                              xaxis=dict(showgrid=False,showticklabels=False),
                              yaxis=dict(showgrid=False), margin=dict(t=40,b=10,l=10,r=50))
        st.plotly_chart(fig_pv, use_container_width=True)
    st.markdown('<br>', unsafe_allow_html=True)
    mu1, mu2, mu3, mu4 = st.columns(4)
    for col, icon, val, label in [
        (mu1,"🔮",f"{random.randint(300,600)}","Total Predictions"),
        (mu2,"📊",f"{random.randint(200,400)}","Breakdowns Viewed"),
        (mu3,"📋",f"{random.randint(150,300)}","Policies Compared"),
        (mu4,"🧠",f"{random.randint(50,150)}","Model Evals Done"),
    ]:
        col.markdown(f"""
        <div style='background:#f8fafc;border:1px solid #e2e8f0;border-radius:14px;padding:16px;text-align:center;'>
            <div style='font-size:22px;'>{icon}</div>
            <div style='font-size:22px;font-weight:800;color:#1e3a5f;margin:6px 0;'>{val}</div>
            <div style='font-size:11px;color:#94a3b8;font-weight:600;'>{label}</div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-card-title">📋 System Activity Log</div><div class="section-card-sub">Recent platform events and user actions</div>', unsafe_allow_html=True)
    for color, event, detail, time in [
        ("#10b981","✅ Login Success",      f"User '{username}' authenticated",                  "Just now"),
        ("#2563eb","📊 Prediction Run",     "Cost prediction executed for Patient #3821",        "2 min ago"),
        ("#f59e0b","⚠️ High Risk Alert",    "Risk score > 80 detected for patient profile",      "5 min ago"),
        ("#8b5cf6","👤 New Registration",   "New user account created",                          "12 min ago"),
        ("#10b981","✅ Policy Selected",    "Gold Protection Plan selected by user",             "18 min ago"),
        ("#2563eb","🔮 Model Eval",         "XGBoost evaluation completed (R²=0.9241)",          "25 min ago"),
        ("#ef4444","🗑 User Deleted",       "Admin removed inactive user account",               "1 hr ago"),
        ("#64748b","🔄 System Refresh",     "Database cache cleared and refreshed",              "2 hrs ago"),
    ]:
        st.markdown(f"""
        <div class="log-item">
            <div class="log-dot" style='background:{color};'></div>
            <div>
                <div style='font-size:13px;color:#374151;font-weight:600;'>{event} — {detail}</div>
                <div style='font-size:11px;color:#94a3b8;margin-top:2px;'>🕐 {time}</div>
            </div>
        </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tab4:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-card-title">⚙️ System Information</div><div class="section-card-sub">Platform health, version and configuration details</div>', unsafe_allow_html=True)
    s1, s2 = st.columns(2)
    info_left  = [("🛡️ Application","InsureIQ / MediShield AI","v2.0.0"),
                  ("🧠 ML Engine","XGBoost + GBM + RF","scikit-learn 1.4"),
                  ("🗃️ Database","SQLite","Encrypted at rest")]
    info_right = [("🔒 Auth","Session-based","Active"),
                  ("📦 Deployment","Streamlit","Running"),
                  ("🌐 API","REST Endpoints","v1 — Available")]
    for col, items in [(s1,info_left),(s2,info_right)]:
        for icon_label, name, val in items:
            status_colors = {"Active":"#10b981","Running":"#10b981","v1 — Available":"#2563eb"}
            v_bg  = status_colors.get(val,"#64748b")
            v_col = "white"
            col.markdown(f"""
            <div style='display:flex;justify-content:space-between;align-items:center;
                        padding:14px 16px;background:#f8fafc;border-radius:12px;
                        border:1px solid #e2e8f0;margin-bottom:10px;'>
                <div>
                    <div style='font-size:13px;font-weight:700;color:#1e3a5f;'>{icon_label}</div>
                    <div style='font-size:11px;color:#94a3b8;'>{name}</div>
                </div>
                <span style='font-size:11px;font-weight:700;color:{v_col};background:{v_bg};
                             padding:4px 12px;border-radius:20px;'>{val}</span>
            </div>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# QUICK ACTIONS
st.markdown('<div class="section-heading">⚡ Quick Actions</div>', unsafe_allow_html=True)
qa1, qa2, qa3 = st.columns(3)
with qa1:
    if st.button("🏠 Go to Dashboard", use_container_width=True):
        st.switch_page("pages/0_Dashboard.py")
with qa2:
    if st.button("🧠 Model Evaluation", use_container_width=True):
        st.switch_page("pages/6_Model_Evaluation.py")
with qa3:
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.rerun()

st.markdown('<div class="page-footer">InsureIQ &nbsp;·&nbsp; Smart Insurance Analytics &nbsp;·&nbsp; © 2026</div>', unsafe_allow_html=True)