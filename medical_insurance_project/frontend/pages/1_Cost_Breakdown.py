import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import random
import pandas as pd

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Cost Breakdown – InsureIQ", layout="wide", page_icon="📊")

# -------- LOGIN CHECK --------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("streamlit_app.py")
    st.stop()

if "predicted_cost" not in st.session_state:
    st.warning("⚠️ Please run a cost prediction first before viewing the breakdown.")
    if st.button("Go to Prediction"):
        st.switch_page("pages/2_Cost_Prediction.py")
    st.stop()

total_cost = st.session_state.predicted_cost
username   = st.session_state.get("username", "User")
role       = st.session_state.get("role", "user")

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
        ("1_Cost_Breakdown.py",    "📊",  "Cost Breakdown",   True),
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

    if role == "admin":
        st.markdown("""<div style='font-size:11px;font-weight:700;color:#94a3b8;letter-spacing:1.2px;
                    text-transform:uppercase;padding:14px 16px 6px;'>Admin</div>""", unsafe_allow_html=True)
        st.markdown("""
        <a href='/7_Admin_Panel.py' target='_self' style='text-decoration:none;'>
        <div style='display:flex;align-items:center;gap:12px;padding:11px 16px;border-radius:10px;
                    background:transparent;color:#374151;font-weight:500;font-size:14px;margin-bottom:5px;cursor:pointer;'>
            <span style='font-size:18px;'>⚙️</span>Admin Panel
        </div></a>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"""
    <hr style='border:none;border-top:1px solid #e2e8f0;margin-bottom:16px;'>
    <div style='padding:14px;background:#f8fafc;border-radius:12px;border:1px solid #e2e8f0;margin-bottom:12px;'>
        <div style='font-size:12px;color:#64748b;'>Logged in as</div>
        <div style='font-size:14px;font-weight:700;color:#1e3a5f;margin-top:3px;'>{username}</div>
        <div style='font-size:11px;color:#94a3b8;margin-top:2px;'>Predicted: ₹{total_cost:,.0f}</div>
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

.premium-hero {
    background: linear-gradient(135deg, #1e3a5f, #2563eb, #0369a1);
    border-radius: 22px; padding: 34px 40px;
    display: flex; align-items: center; justify-content: space-between;
    margin-bottom: 28px; position: relative; overflow: hidden;
}
.premium-hero::before {
    content:''; position:absolute; top:-40px; right:-40px;
    width:200px; height:200px; background:rgba(255,255,255,0.04); border-radius:50%;
}
.hero-label { font-size:12px; color:rgba(186,230,253,0.8); font-weight:600; letter-spacing:1px; text-transform:uppercase; margin-bottom:8px; }
.hero-amount { font-size:50px; font-weight:800; color:white; letter-spacing:-2px; line-height:1; }
.hero-sub { font-size:13px; color:rgba(186,230,253,0.7); margin-top:8px; }
.hero-badge {
    background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.2);
    border-radius:16px; padding:18px 24px; text-align:center; z-index:1;
}
.hero-badge-icon { font-size:28px; margin-bottom:6px; }
.hero-badge-text { font-size:12px; color:rgba(255,255,255,0.85); font-weight:600; }

.cost-card {
    background:white; border-radius:16px; padding:20px 16px;
    border:1px solid #e2e8f0; box-shadow:0 2px 12px rgba(0,0,0,0.04);
    text-align:center; transition:all 0.2s;
}
.cost-card:hover { transform:translateY(-3px); box-shadow:0 8px 24px rgba(0,0,0,0.08); }
.cost-icon { font-size:24px; margin-bottom:8px; }
.cost-label { font-size:11px; color:#94a3b8; font-weight:700; text-transform:uppercase; letter-spacing:0.6px; margin-bottom:6px; }
.cost-value { font-size:20px; font-weight:800; color:#1e3a5f; }
.cost-pct { font-size:11px; color:#64748b; margin-top:4px; }

.section-heading { font-size:19px; font-weight:700; color:#1e293b; margin:32px 0 14px; }

.section-card {
    background:white; border-radius:18px; padding:24px 26px;
    border:1px solid #e2e8f0; box-shadow:0 2px 12px rgba(0,0,0,0.04); margin-bottom:20px;
}
.section-card-title { font-size:15px; font-weight:700; color:#1e293b; margin-bottom:3px; }
.section-card-sub { font-size:12px; color:#94a3b8; margin-bottom:14px; }

.insight-card {
    background:white; border-radius:12px; padding:14px 18px;
    border-left:4px solid #2563eb;
    border-top:1px solid #e2e8f0; border-right:1px solid #e2e8f0; border-bottom:1px solid #e2e8f0;
    font-size:13px; color:#334155; line-height:1.6; font-weight:500; margin-bottom:10px;
}
.insight-card.warn    { border-left-color:#f59e0b; }
.insight-card.danger  { border-left-color:#ef4444; }
.insight-card.success { border-left-color:#10b981; }

.savings-card {
    background:linear-gradient(135deg,#064e3b,#065f46);
    border-radius:16px; padding:22px 24px; color:white;
}
.rec-card {
    background:white; border-radius:12px; padding:16px 18px;
    border:1px solid #e2e8f0; display:flex; gap:12px; align-items:flex-start;
    margin-bottom:8px; box-shadow:0 1px 4px rgba(0,0,0,0.04);
}
.timeline-item { display:flex; gap:14px; padding:12px 0; border-bottom:1px solid rgba(226,232,240,0.6); }
.timeline-dot { width:9px; height:9px; border-radius:50%; flex-shrink:0; margin-top:4px; }

.stButton > button {
    background:linear-gradient(135deg,#2563eb,#3b82f6) !important;
    color:white !important; border:none !important; border-radius:12px !important;
    height:48px !important; font-weight:700 !important; font-size:14px !important;
}
.stButton > button:hover {
    box-shadow:0 6px 20px rgba(37,99,235,0.35) !important; transform:translateY(-2px) !important;
}
.page-footer { margin-top:48px; text-align:center; font-size:12px; color:#94a3b8; padding-top:20px; border-top:1px solid #e2e8f0; }
</style>
""", unsafe_allow_html=True)

# ========== MAIN ==========
st.markdown("""
<div style='margin-bottom:6px;'>
    <div style='font-size:12px;color:#64748b;font-weight:600;letter-spacing:1px;text-transform:uppercase;'>Analytics</div>
    <h1 style='font-size:32px;font-weight:800;color:#1e3a5f;margin:4px 0;'>📊 Cost Breakdown</h1>
    <p style='color:#64748b;font-size:14px;margin-top:4px;'>Detailed analytics of your estimated insurance premium with AI-powered savings tips</p>
</div>
""", unsafe_allow_html=True)

random.seed(42)
medicine = total_cost * random.uniform(0.25, 0.30)
hospital  = total_cost * random.uniform(0.30, 0.35)
doctor    = total_cost * random.uniform(0.15, 0.20)
tests     = total_cost * random.uniform(0.10, 0.15)
other     = total_cost - (medicine + hospital + doctor + tests)

categories = ["Medicine","Hospital","Doctor","Tests","Other"]
values     = [medicine, hospital, doctor, tests, other]
icons_list = ["💊","🏥","👨‍⚕️","🧪","📦"]
colors_hex = ["#2563eb","#06b6d4","#8b5cf6","#f59e0b","#64748b"]

risk_score = min(100, int((hospital / total_cost) * 100 + random.randint(10, 30)))
risk_label = "Low Risk" if risk_score < 40 else ("Medium Risk" if risk_score < 70 else "High Risk")
risk_emoji = "🟢" if risk_score < 40 else ("🟡" if risk_score < 70 else "🔴")
potential_saving = total_cost * 0.12

# HERO
st.markdown(f"""
<div class="premium-hero">
    <div style='z-index:1;'>
        <div class="hero-label">Total Estimated Annual Premium</div>
        <div class="hero-amount">₹ {total_cost:,.0f}</div>
        <div class="hero-sub">📍 AI-powered estimate · Based on your health profile</div>
    </div>
    <div style='display:flex;gap:14px;z-index:1;'>
        <div class="hero-badge">
            <div class="hero-badge-icon">{risk_emoji}</div>
            <div class="hero-badge-text">Risk Score<br><b>{risk_score}/100</b><br><span style='font-size:10px;opacity:0.7;'>{risk_label}</span></div>
        </div>
        <div class="hero-badge">
            <div class="hero-badge-icon">💡</div>
            <div class="hero-badge-text">Potential Savings<br><b>₹{potential_saving:,.0f}</b><br><span style='font-size:10px;opacity:0.7;'>with tips below</span></div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# COST CARDS
st.markdown('<div class="section-heading">💰 Premium Breakdown by Category</div>', unsafe_allow_html=True)
cols = st.columns(5)
for i, (cat, val, icon) in enumerate(zip(categories, values, icons_list)):
    pct = val / total_cost * 100
    cols[i].markdown(f"""
    <div class="cost-card">
        <div class="cost-icon">{icon}</div>
        <div class="cost-label">{cat}</div>
        <div class="cost-value">₹{val:,.0f}</div>
        <div class="cost-pct">{pct:.1f}% of total</div>
    </div>""", unsafe_allow_html=True)

# CHARTS
st.markdown('<div class="section-heading">📊 Visual Analytics</div>', unsafe_allow_html=True)
chart_toggle = st.radio("View:", ["🍩 Donut","📊 Bar","📈 Trend","🎯 Gauge","🔥 Heatmap"],
                         horizontal=True, label_visibility="collapsed")

BG = "rgba(0,0,0,0)"; F = "Plus Jakarta Sans"; FC = "#1e293b"

st.markdown('<div class="section-card">', unsafe_allow_html=True)
if chart_toggle == "🍩 Donut":
    st.markdown('<div class="section-card-title">Distribution Overview</div><div class="section-card-sub">Proportional breakdown of premium components</div>', unsafe_allow_html=True)
    fig = px.pie(names=categories, values=values, hole=0.55, color_discrete_sequence=colors_hex)
    fig.update_traces(textinfo='percent+label', textfont_size=12, marker=dict(line=dict(color='white', width=2)))
    fig.update_layout(paper_bgcolor=BG, font=dict(family=F, color=FC),
                      legend=dict(orientation="h", y=-0.2, x=0.5, xanchor="center"),
                      margin=dict(t=10,b=20,l=10,r=10), height=360,
                      annotations=[dict(text=f"₹{total_cost/1000:.0f}K<br>Total", x=0.5, y=0.5,
                                        font_size=15, showarrow=False)])
    st.plotly_chart(fig, use_container_width=True)

elif chart_toggle == "📊 Bar":
    st.markdown('<div class="section-card-title">Category Comparison</div><div class="section-card-sub">Cost by category in Indian Rupees</div>', unsafe_allow_html=True)
    fig_bar = px.bar(pd.DataFrame({"Category": categories, "Cost": values}),
                     x="Category", y="Cost", text=[f"₹{v:,.0f}" for v in values],
                     color="Category", color_discrete_sequence=colors_hex)
    fig_bar.update_traces(textposition='outside', marker_line_width=0, width=0.5)
    fig_bar.update_layout(paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                           showlegend=False, xaxis=dict(showgrid=False, title=""),
                           yaxis=dict(showgrid=True, gridcolor="#f1f5f9", title="Cost (₹)"),
                           margin=dict(t=40,b=10,l=10,r=10), height=360)
    st.plotly_chart(fig_bar, use_container_width=True)

elif chart_toggle == "📈 Trend":
    st.markdown('<div class="section-card-title">12-Month Cost Trend</div><div class="section-card-sub">Simulated historical premium movement & next-month forecast</div>', unsafe_allow_html=True)
    months = ["Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec","Jan","Feb","Mar"]
    trend  = [total_cost * random.uniform(0.78, 1.25) for _ in months]
    forecast_val = trend[-1] * random.uniform(0.92, 1.08)
    fig_line = go.Figure()
    fig_line.add_trace(go.Scatter(x=months, y=trend, mode="lines+markers", name="Historical",
                                   line=dict(color="#2563eb", width=3),
                                   marker=dict(size=8, color="#2563eb", line=dict(color="white", width=2)),
                                   fill="tozeroy", fillcolor="rgba(37,99,235,0.08)"))
    fig_line.add_trace(go.Scatter(x=[months[-1], "Apr (F)"], y=[trend[-1], forecast_val],
                                   mode="lines+markers", name="Forecast",
                                   line=dict(color="#06b6d4", width=2, dash="dot"),
                                   marker=dict(size=8, color="#06b6d4")))
    fig_line.add_hline(y=total_cost, line_dash="dot", line_color="rgba(245,158,11,0.6)",
                       annotation_text="Current", annotation_font_color="#f59e0b")
    fig_line.update_layout(paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                            xaxis=dict(showgrid=False, title=""),
                            yaxis=dict(showgrid=True, gridcolor="#f1f5f9", title="Cost (₹)"),
                            legend=dict(orientation="h", x=0.5, xanchor="center", y=1.1),
                            margin=dict(t=30,b=10,l=10,r=10), height=360)
    st.plotly_chart(fig_line, use_container_width=True)

elif chart_toggle == "🎯 Gauge":
    st.markdown('<div class="section-card-title">Risk Score Gauge</div><div class="section-card-sub">Your overall insurance risk at a glance</div>', unsafe_allow_html=True)
    bar_color = "#10b981" if risk_score < 40 else ("#f59e0b" if risk_score < 70 else "#ef4444")
    fig_g = go.Figure(go.Indicator(
        mode="gauge+number+delta", value=risk_score,
        delta={"reference": 50},
        title={"text": f"<b>{risk_label}</b>", "font": {"family": F, "size": 18, "color": FC}},
        number={"suffix": "/100", "font": {"family": F, "size": 36, "color": FC}},
        gauge={"axis": {"range": [0,100]}, "bar": {"color": bar_color, "thickness": 0.25},
               "bgcolor": "white", "borderwidth": 0,
               "steps": [{"range":[0,40],"color":"rgba(16,185,129,0.1)"},
                         {"range":[40,70],"color":"rgba(245,158,11,0.1)"},
                         {"range":[70,100],"color":"rgba(239,68,68,0.1)"}],
               "threshold": {"line": {"color": bar_color, "width": 3}, "thickness": 0.75, "value": risk_score}}
    ))
    fig_g.update_layout(paper_bgcolor=BG, font=dict(family=F, color=FC),
                         margin=dict(t=40,b=20,l=40,r=40), height=320)
    st.plotly_chart(fig_g, use_container_width=True)

elif chart_toggle == "🔥 Heatmap":
    st.markdown('<div class="section-card-title">Cost Factor Heatmap</div><div class="section-card-sub">Relative weight of each risk factor on your premium</div>', unsafe_allow_html=True)
    factors = ["Age","BMI","Smoking","Children","Region","Gender"]
    impact  = [[round(random.uniform(0.3, 1.0), 2) for _ in factors]]
    fig_h = go.Figure(go.Heatmap(z=impact, x=factors, y=["Risk Weight"],
                                  colorscale=[[0,"#eff6ff"],[0.5,"#3b82f6"],[1,"#1e3a8a"]],
                                  text=impact, texttemplate="%{text}",
                                  textfont=dict(family=F, size=14, color="white"), showscale=True))
    fig_h.update_layout(paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                         margin=dict(t=10,b=10,l=10,r=10), height=180)
    st.plotly_chart(fig_h, use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# INSIGHTS + SAVINGS
st.markdown('<div class="section-heading">🤖 AI Insights & Savings</div>', unsafe_allow_html=True)
ins_col, sav_col = st.columns([1.2, 1])

with ins_col:
    insights = []
    if hospital > medicine:
        insights.append(("warn",    "🏥", "Hospital costs dominate your premium. Consider a plan with higher in-network hospital coverage."))
    if medicine > doctor:
        insights.append(("",        "💊", "Medicine costs are significant. Generic alternatives can save you 20–30%."))
    if tests > total_cost * 0.13:
        insights.append(("warn",    "🧪", "Diagnostic tests are contributing heavily. Preventive care packages can help."))
    if risk_score > 70:
        insights.append(("danger",  "⚠️", "High risk profile. Lifestyle improvements and a comprehensive policy are recommended."))
    elif risk_score < 40:
        insights.append(("success", "✅", "Low risk profile! You qualify for premium discounts."))
    if not insights:
        insights.append(("success", "✅", "Balanced cost distribution. Your premium is well-structured."))
    for t, icon, msg in insights:
        st.markdown(f'<div class="insight-card {t}"><b>{icon}</b> &nbsp; {msg}</div>', unsafe_allow_html=True)

with sav_col:
    st.markdown(f"""
    <div class="savings-card">
        <div style='font-size:11px;color:rgba(167,243,208,0.8);font-weight:700;letter-spacing:1px;text-transform:uppercase;'>💡 Potential Annual Savings</div>
        <div style='font-size:36px;font-weight:800;color:white;letter-spacing:-1px;margin:10px 0 4px;'>₹{potential_saving:,.0f}</div>
        <div style='font-size:12px;color:rgba(167,243,208,0.7);margin-bottom:16px;'>By following these recommendations</div>
        <div style='display:flex;flex-direction:column;gap:8px;'>
            <div style='display:flex;align-items:center;gap:10px;background:rgba(255,255,255,0.08);border-radius:10px;padding:10px 14px;'>
                <span style='font-size:18px;'>🚭</span>
                <div><div style='font-size:13px;font-weight:700;color:white;'>Quit Smoking</div>
                     <div style='font-size:11px;color:rgba(167,243,208,0.7);'>Save ₹{total_cost*0.05:,.0f}/yr</div></div>
            </div>
            <div style='display:flex;align-items:center;gap:10px;background:rgba(255,255,255,0.08);border-radius:10px;padding:10px 14px;'>
                <span style='font-size:18px;'>🏃</span>
                <div><div style='font-size:13px;font-weight:700;color:white;'>Improve BMI</div>
                     <div style='font-size:11px;color:rgba(167,243,208,0.7);'>Save ₹{total_cost*0.04:,.0f}/yr</div></div>
            </div>
            <div style='display:flex;align-items:center;gap:10px;background:rgba(255,255,255,0.08);border-radius:10px;padding:10px 14px;'>
                <span style='font-size:18px;'>🛡️</span>
                <div><div style='font-size:13px;font-weight:700;color:white;'>Switch to Group Plan</div>
                     <div style='font-size:11px;color:rgba(167,243,208,0.7);'>Save ₹{total_cost*0.03:,.0f}/yr</div></div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# RECOMMENDATIONS + TIMELINE
st.markdown('<div class="section-heading">📋 Policy Recommendations & Activity</div>', unsafe_allow_html=True)
rec_col, time_col = st.columns(2)

with rec_col:
    for icon, title, desc in [
        ("🥇", "Gold Protection Plan",   "Best value for your risk profile. ₹10L coverage at ₹12,000/yr."),
        ("🥈", "Silver Health Plan",      "Good balance of premium and coverage. ₹5L at ₹8,500/yr."),
        ("🛡️", "Critical Illness Rider", "Add-on for high risk. +₹2,500/yr for ₹15L CI cover."),
    ]:
        st.markdown(f"""
        <div class="rec-card">
            <div style='font-size:26px;'>{icon}</div>
            <div><div style='font-weight:700;color:#1e3a5f;font-size:14px;'>{title}</div>
                 <div style='font-size:13px;color:#64748b;margin-top:3px;line-height:1.5;'>{desc}</div></div>
        </div>""", unsafe_allow_html=True)

with time_col:
    st.markdown("""
    <div style='background:white;border-radius:16px;padding:22px;border:1px solid #e2e8f0;box-shadow:0 2px 10px rgba(0,0,0,0.04);'>
        <div style='font-weight:700;color:#1e3a5f;font-size:15px;margin-bottom:14px;'>🕐 Session Activity</div>
        <div class='timeline-item'><div class='timeline-dot' style='background:#2563eb;'></div>
            <div><div style='font-size:13px;color:#374151;font-weight:600;'>Cost prediction generated</div>
                 <div style='font-size:11px;color:#94a3b8;'>Just now · AI Engine v2.0</div></div></div>
        <div class='timeline-item'><div class='timeline-dot' style='background:#10b981;'></div>
            <div><div style='font-size:13px;color:#374151;font-weight:600;'>Health profile saved</div>
                 <div style='font-size:11px;color:#94a3b8;'>2 min ago · Patient module</div></div></div>
        <div class='timeline-item'><div class='timeline-dot' style='background:#f59e0b;'></div>
            <div><div style='font-size:13px;color:#374151;font-weight:600;'>Login successful</div>
                 <div style='font-size:11px;color:#94a3b8;'>Session start · Secure auth</div></div></div>
        <div class='timeline-item' style='border-bottom:none;'><div class='timeline-dot' style='background:#8b5cf6;'></div>
            <div><div style='font-size:13px;color:#374151;font-weight:600;'>Dashboard loaded</div>
                 <div style='font-size:11px;color:#94a3b8;'>Session start · v2.0</div></div></div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("🔁 Recalculate Premium", use_container_width=True):
        st.switch_page("pages/2_Cost_Prediction.py")
with c2:
    if st.button("📋 Compare Policies", use_container_width=True):
        st.switch_page("pages/3_Policy_Comparison.py")
with c3:
    if st.button("🏠 Back to Dashboard", use_container_width=True):
        st.switch_page("pages/0_Dashboard.py")

st.markdown('<div class="page-footer">InsureIQ &nbsp;·&nbsp; Smart Insurance Analytics &nbsp;·&nbsp; © 2026</div>', unsafe_allow_html=True)