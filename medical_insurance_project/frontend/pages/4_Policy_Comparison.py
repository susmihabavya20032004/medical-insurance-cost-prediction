import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Policy Comparison", layout="wide", page_icon="🏥")

# -------- LOGIN PROTECTION --------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠ Please login first to access this page")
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
        active = "Policy_Comparison" in page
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

[data-testid="stAppViewContainer"] { background: #f0f4f8; }
[data-testid="stSidebar"] { background: white !important; border-right: 1px solid #e2e8f0; }

.plan-card {
    background: white;
    border-radius: 18px;
    padding: 22px;
    border: 2px solid #e2e8f0;
    text-align: center;
    cursor: pointer;
    transition: all 0.2s;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    height: 100%;
}

.plan-card.selected {
    border-color: #2563eb;
    box-shadow: 0 0 0 4px rgba(37,99,235,0.12), 0 4px 20px rgba(37,99,235,0.2);
}

.plan-card.best {
    background: linear-gradient(135deg, #1e3a5f, #2563eb);
    color: white;
    border: none;
}

.section-card {
    background: white;
    border-radius: 20px;
    padding: 28px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05), 0 8px 30px rgba(0,0,0,0.05);
    border: 1px solid #e2e8f0;
    margin-bottom: 24px;
}

.section-label {
    font-size: 12px;
    font-weight: 700;
    color: #2563eb;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 20px;
}

.stButton > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    height: 50px !important;
    background: linear-gradient(135deg, #2563eb, #3b82f6) !important;
    color: white !important;
    border: none !important;
    box-shadow: 0 4px 15px rgba(37,99,235,0.35) !important;
}

label { font-size: 14px !important; font-weight: 600 !important; color: #374151 !important; }

.stat-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1d4ed8;
    font-weight: 700;
    font-size: 13px;
    padding: 6px 14px;
    border-radius: 50px;
    margin: 4px;
}
</style>
""", unsafe_allow_html=True)

# -------- DATA --------
policies = pd.DataFrame({
    "Policy Name": ["Basic Care Plan", "Silver Health Plan", "Gold Protection Plan", "Premium Elite Plan"],
    "Coverage": ["₹3 Lakh", "₹5 Lakh", "₹10 Lakh", "₹25 Lakh"],
    "Coverage_Num": [300000, 500000, 1000000, 2500000],
    "Premium": [5000, 8500, 12000, 20000],
    "Rating": [4.1, 4.3, 4.5, 4.7],
    "Claim Ratio": [92, 94, 96, 97],
    "Hospitals": [5000, 6500, 8000, 10000],
    "Icon": ["🥉", "🥈", "🥇", "👑"],
})

best_idx = policies["Rating"].idxmax()

# -------- HEADER --------
col1, col2 = st.columns([6, 1])
with col1:
    st.markdown("""
    <div style='margin-bottom:8px;'>
        <div style='font-size:13px;color:#64748b;font-weight:600;letter-spacing:1px;text-transform:uppercase;'>Insurance Plans</div>
        <h1 style='font-size:32px;font-weight:800;color:#1e3a5f;margin:4px 0 0 0;'>
            🏥 Compare Insurance Plans
        </h1>
        <p style='color:#64748b;margin-top:6px;font-size:15px;'>
            Find the best policy tailored to your health profile and budget
        </p>
    </div>""", unsafe_allow_html=True)
with col2:
    if st.button("⬅ Back"):
        st.switch_page("pages/0_Dashboard.py")

st.markdown("<br>", unsafe_allow_html=True)

# -------- PLAN CARDS --------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-label">📌 Select Your Plan</div>', unsafe_allow_html=True)

plan_cols = st.columns(4)
selected_plan = st.session_state.get("selected_plan", policies["Policy Name"][best_idx])

for i, (col, (_, row)) in enumerate(zip(plan_cols, policies.iterrows())):
    is_best = i == best_idx
    is_selected = row["Policy Name"] == selected_plan

    with col:
        if is_best:
            st.markdown(f"""
            <div class='plan-card best {"selected" if is_selected else ""}'>
                <div style='font-size:10px;font-weight:700;letter-spacing:2px;opacity:0.8;margin-bottom:8px;'>⭐ RECOMMENDED</div>
                <div style='font-size:30px;'>{row['Icon']}</div>
                <div style='font-weight:800;font-size:15px;margin:10px 0 6px;'>{row['Policy Name']}</div>
                <div style='font-size:22px;font-weight:800;margin-bottom:4px;'>₹{row['Premium']:,}</div>
                <div style='opacity:0.8;font-size:12px;'>per year</div>
                <div style='background:rgba(255,255,255,0.25);border-radius:8px;padding:6px;margin-top:12px;font-size:13px;font-weight:600;'>
                    {row['Coverage']} Coverage
                </div>
            </div>""", unsafe_allow_html=True)
        else:
            border = "border-color:#2563eb;" if is_selected else ""
            st.markdown(f"""
            <div class='plan-card {"selected" if is_selected else ""}' style='{border}'>
                <div style='font-size:30px;'>{row['Icon']}</div>
                <div style='font-weight:800;font-size:14px;color:#1e3a5f;margin:10px 0 6px;'>{row['Policy Name']}</div>
                <div style='font-size:22px;font-weight:800;color:#2563eb;margin-bottom:4px;'>₹{row['Premium']:,}</div>
                <div style='color:#64748b;font-size:12px;'>per year</div>
                <div style='background:#f0f4f8;border-radius:8px;padding:6px;margin-top:12px;font-size:13px;font-weight:600;color:#374151;'>
                    {row['Coverage']} Coverage
                </div>
            </div>""", unsafe_allow_html=True)

        if st.button(f"{'✓ Selected' if is_selected else 'Select'}", key=f"plan_{i}", use_container_width=True):
            st.session_state.selected_plan = row["Policy Name"]
            st.rerun()

st.markdown('</div>', unsafe_allow_html=True)

# -------- SELECTED PLAN DETAILS --------
selected_data = policies[policies["Policy Name"] == selected_plan].iloc[0]

st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown(f'<div class="section-label">📋 {selected_plan} — Detailed Overview</div>', unsafe_allow_html=True)

d1, d2, d3, d4 = st.columns(4)
metrics = [
    (d1, "💰", "Annual Premium", f"₹{selected_data['Premium']:,}", "#eff6ff", "#bfdbfe", "#1d4ed8"),
    (d2, "🏥", "Coverage Amount", selected_data['Coverage'], "#f0fdf4", "#bbf7d0", "#15803d"),
    (d3, "⭐", "Plan Rating", f"{selected_data['Rating']} / 5.0", "#faf5ff", "#e9d5ff", "#6b21a8"),
    (d4, "✅", "Claim Ratio", f"{selected_data['Claim Ratio']}%", "#fff7ed", "#fed7aa", "#c2410c"),
]
for col, icon, title, val, bg, border, color in metrics:
    col.markdown(f"""
    <div style='background:{bg};border:1px solid {border};border-radius:14px;padding:18px;text-align:center;'>
        <div style='font-size:24px;margin-bottom:8px;'>{icon}</div>
        <div style='font-size:11px;font-weight:700;color:{color};letter-spacing:1px;'>{title.upper()}</div>
        <div style='font-size:20px;font-weight:800;color:#1e3a5f;margin-top:6px;'>{val}</div>
    </div>""", unsafe_allow_html=True)

st.markdown(f"""
<br>
<div style='display:flex;gap:12px;flex-wrap:wrap;'>
    <span class='stat-pill'>🏨 {selected_data['Hospitals']:,} Network Hospitals</span>
    <span class='stat-pill'>📋 {selected_data['Claim Ratio']}% Claim Settlement</span>
    <span class='stat-pill'>💊 Cashless Treatment Available</span>
    <span class='stat-pill'>🌍 Pan India Coverage</span>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# -------- CHARTS --------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-label">📊 Plan Analytics</div>', unsafe_allow_html=True)

cA, cB = st.columns(2)

with cA:
    fig_rating = go.Figure(go.Bar(
        x=policies["Policy Name"],
        y=policies["Rating"],
        text=policies["Rating"],
        textposition='outside',
        marker=dict(
            color=["#bfdbfe", "#93c5fd", "#3b82f6", "#2563eb"],
            line=dict(width=0)
        )
    ))
    fig_rating.update_layout(
        title="⭐ Plan Ratings",
        height=280,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        yaxis=dict(range=[3.5, 5], showgrid=True, gridcolor='#f1f5f9'),
        xaxis=dict(showgrid=False),
        font=dict(family='Plus Jakarta Sans', size=12),
        margin=dict(t=40, b=20, l=20, r=20)
    )
    st.plotly_chart(fig_rating, use_container_width=True)

with cB:
    fig_claim = go.Figure()
    fig_claim.add_trace(go.Scatter(
        x=policies["Policy Name"],
        y=policies["Claim Ratio"],
        mode='lines+markers+text',
        text=policies["Claim Ratio"].apply(lambda x: f"{x}%"),
        textposition='top center',
        line=dict(color='#2563eb', width=3),
        marker=dict(size=10, color='#2563eb', line=dict(color='white', width=2)),
        fill='tozeroy',
        fillcolor='rgba(37,99,235,0.08)'
    ))
    fig_claim.update_layout(
        title="✅ Claim Settlement Ratio",
        height=280,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        yaxis=dict(range=[88, 100], showgrid=True, gridcolor='#f1f5f9'),
        xaxis=dict(showgrid=False),
        font=dict(family='Plus Jakarta Sans', size=12),
        margin=dict(t=40, b=20, l=20, r=20)
    )
    st.plotly_chart(fig_claim, use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# -------- TABLE --------
st.markdown('<div class="section-card">', unsafe_allow_html=True)
st.markdown('<div class="section-label">📋 Full Comparison Table</div>', unsafe_allow_html=True)

display_df = policies[["Policy Name", "Coverage", "Premium", "Rating", "Claim Ratio", "Hospitals"]].copy()
display_df["Premium"] = display_df["Premium"].apply(lambda x: f"₹{x:,}")
display_df["Hospitals"] = display_df["Hospitals"].apply(lambda x: f"{x:,}")
display_df["Claim Ratio"] = display_df["Claim Ratio"].apply(lambda x: f"{x}%")

st.dataframe(display_df, use_container_width=True, hide_index=True)

st.markdown('</div>', unsafe_allow_html=True)

# -------- ADVISOR + CTA --------
cta_col, adv_col = st.columns([2, 1])

with cta_col:
    if st.button(f"✅ Proceed with {selected_plan}", use_container_width=True):
        st.success(f"🎉 You've selected **{selected_plan}**. Our team will get in touch shortly!")

with adv_col:
    st.markdown("""
    <div style='background:white;border-radius:16px;padding:20px;border:1px solid #e2e8f0;
                box-shadow:0 2px 8px rgba(0,0,0,0.05);display:flex;gap:14px;align-items:center;'>
        <div style='font-size:36px;'>👨‍💼</div>
        <div>
            <div style='font-weight:800;color:#1e3a5f;font-size:15px;'>John Doe</div>
            <div style='color:#64748b;font-size:12px;'>Insurance Advisor · 10+ yrs</div>
            <a href='mailto:doe@gmail.com' style='color:#2563eb;font-size:12px;font-weight:700;text-decoration:none;'>
                📧 Contact Now →
            </a>
        </div>
    </div>""", unsafe_allow_html=True)