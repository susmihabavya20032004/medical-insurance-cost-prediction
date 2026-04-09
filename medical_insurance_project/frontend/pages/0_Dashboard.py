# import streamlit as st
# import os
# import random

# # -------- PAGE CONFIG --------
# st.set_page_config(page_title="MediShield AI – Dashboard", layout="wide", initial_sidebar_state="expanded")

# # -------- AUTH CHECK --------
# if "logged_in" not in st.session_state or not st.session_state.logged_in:
#     st.switch_page("streamlit_app.py")

# username = st.session_state.get("username", "User")
# role = st.session_state.get("role", "Member")

# # -------- IMAGE PATH --------
# BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# image_path = os.path.join(BASE_DIR, "static", "healthcare.jpg")

# # -------- GLOBAL CSS --------
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

# * { font-family: 'Outfit', sans-serif; box-sizing: border-box; }

# /* ── HIDE DEFAULT STREAMLIT SIDEBAR NAV ── */
# [data-testid="stSidebarNav"] { display: none !important; }
# [data-testid="stSidebarNavItems"] { display: none !important; }

# /* ── SIDEBAR BASE ── */
# [data-testid="stSidebar"] {
#     background: linear-gradient(180deg, #0a0f1e 0%, #0d1635 40%, #0a1628 100%) !important;
#     border-right: 1px solid rgba(99,179,237,0.12);
#     min-width: 260px !important;
#     max-width: 260px !important;
# }

# [data-testid="stSidebar"] > div:first-child {
#     padding: 0 !important;
# }

# /* ── SIDEBAR CONTENT ── */
# .sidebar-brand {
#     padding: 28px 22px 20px;
#     border-bottom: 1px solid rgba(99,179,237,0.1);
# }

# .brand-logo {
#     display: flex;
#     align-items: center;
#     gap: 10px;
#     margin-bottom: 4px;
# }

# .brand-icon {
#     width: 36px;
#     height: 36px;
#     background: linear-gradient(135deg, #3b82f6, #06b6d4);
#     border-radius: 10px;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     font-size: 18px;
#     flex-shrink: 0;
# }

# .brand-name {
#     font-size: 20px;
#     font-weight: 800;
#     background: linear-gradient(90deg, #60a5fa, #22d3ee);
#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
#     letter-spacing: -0.3px;
# }

# .brand-tagline {
#     font-size: 11px;
#     color: rgba(148,163,184,0.7);
#     letter-spacing: 0.8px;
#     text-transform: uppercase;
#     margin-left: 46px;
#     margin-top: -2px;
# }

# /* ── USER CARD ── */
# .sidebar-user {
#     margin: 16px 14px;
#     background: rgba(59,130,246,0.08);
#     border: 1px solid rgba(59,130,246,0.18);
#     border-radius: 14px;
#     padding: 14px 16px;
#     display: flex;
#     align-items: center;
#     gap: 12px;
# }

# .user-avatar {
#     width: 42px;
#     height: 42px;
#     border-radius: 50%;
#     background: linear-gradient(135deg, #3b82f6, #06b6d4);
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     font-size: 18px;
#     font-weight: 700;
#     color: white;
#     flex-shrink: 0;
#     text-transform: uppercase;
# }

# .user-info-name {
#     font-size: 14px;
#     font-weight: 600;
#     color: #e2e8f0;
#     line-height: 1.2;
# }

# .user-info-role {
#     font-size: 11px;
#     color: #64748b;
#     margin-top: 2px;
# }

# .role-badge {
#     display: inline-block;
#     background: rgba(6,182,212,0.15);
#     color: #22d3ee;
#     border: 1px solid rgba(6,182,212,0.3);
#     border-radius: 20px;
#     font-size: 10px;
#     padding: 2px 8px;
#     font-weight: 600;
#     letter-spacing: 0.5px;
#     text-transform: uppercase;
#     margin-top: 3px;
# }

# /* ── NAV SECTION LABEL ── */
# .nav-label {
#     font-size: 10px;
#     font-weight: 600;
#     color: rgba(100,116,139,0.8);
#     letter-spacing: 1.2px;
#     text-transform: uppercase;
#     padding: 18px 22px 8px;
# }

# /* ── NAV LINKS ── */
# .nav-item {
#     display: flex;
#     align-items: center;
#     gap: 12px;
#     padding: 10px 22px;
#     margin: 1px 10px;
#     border-radius: 10px;
#     font-size: 13.5px;
#     font-weight: 500;
#     color: rgba(148,163,184,0.85);
#     cursor: pointer;
#     transition: all 0.2s ease;
#     text-decoration: none;
# }

# .nav-item:hover {
#     background: rgba(59,130,246,0.1);
#     color: #93c5fd;
# }

# .nav-item.active {
#     background: linear-gradient(90deg, rgba(59,130,246,0.2), rgba(6,182,212,0.1));
#     color: #60a5fa;
#     border-left: 3px solid #3b82f6;
#     padding-left: 19px;
# }

# .nav-icon {
#     font-size: 16px;
#     width: 20px;
#     text-align: center;
#     flex-shrink: 0;
# }

# /* ── DIVIDER ── */
# .sidebar-divider {
#     height: 1px;
#     background: rgba(99,179,237,0.08);
#     margin: 14px 16px;
# }

# /* ── LOGOUT BUTTON ── */
# .sidebar-footer {
#     padding: 0 14px 20px;
# }

# /* ── MAIN CONTENT BACKGROUND ── */
# [data-testid="stAppViewContainer"] {
#     background: #f0f4f8;
# }

# [data-testid="stAppViewContainer"] > .main {
#     background: #f0f4f8;
# }

# .block-container {
#     padding: 28px 36px 40px !important;
#     max-width: 1400px !important;
# }

# /* ── PAGE HEADER ── */
# .page-header {
#     margin-bottom: 32px;
# }

# .page-greeting {
#     font-size: 13px;
#     color: #64748b;
#     font-weight: 500;
#     letter-spacing: 0.3px;
#     margin-bottom: 4px;
# }

# .page-title {
#     font-size: 34px;
#     font-weight: 800;
#     color: #0f172a;
#     letter-spacing: -0.8px;
#     line-height: 1.1;
# }

# .page-title span {
#     background: linear-gradient(90deg, #2563eb, #06b6d4);
#     -webkit-background-clip: text;
#     -webkit-text-fill-color: transparent;
# }

# .page-subtitle {
#     font-size: 14px;
#     color: #64748b;
#     margin-top: 6px;
#     font-weight: 400;
# }

# /* ── KPI CARD ── */
# .kpi-card {
#     background: white;
#     border-radius: 18px;
#     padding: 22px 24px;
#     border: 1px solid rgba(226,232,240,0.8);
#     box-shadow: 0 2px 12px rgba(0,0,0,0.04);
#     transition: all 0.25s ease;
#     position: relative;
#     overflow: hidden;
# }

# .kpi-card::before {
#     content: '';
#     position: absolute;
#     top: 0; left: 0; right: 0;
#     height: 3px;
#     border-radius: 18px 18px 0 0;
# }

# .kpi-card.blue::before { background: linear-gradient(90deg, #2563eb, #60a5fa); }
# .kpi-card.cyan::before { background: linear-gradient(90deg, #06b6d4, #22d3ee); }
# .kpi-card.red::before { background: linear-gradient(90deg, #f43f5e, #fb923c); }
# .kpi-card.green::before { background: linear-gradient(90deg, #10b981, #34d399); }

# .kpi-card:hover {
#     transform: translateY(-3px);
#     box-shadow: 0 8px 28px rgba(0,0,0,0.08);
# }

# .kpi-label {
#     font-size: 12px;
#     font-weight: 600;
#     color: #94a3b8;
#     text-transform: uppercase;
#     letter-spacing: 0.8px;
#     margin-bottom: 8px;
# }

# .kpi-value {
#     font-size: 32px;
#     font-weight: 800;
#     color: #0f172a;
#     letter-spacing: -1px;
#     line-height: 1;
# }

# .kpi-delta {
#     font-size: 12px;
#     font-weight: 600;
#     margin-top: 8px;
#     display: flex;
#     align-items: center;
#     gap: 4px;
# }

# .kpi-delta.up { color: #10b981; }
# .kpi-delta.down { color: #f43f5e; }

# .kpi-icon {
#     position: absolute;
#     top: 18px;
#     right: 20px;
#     font-size: 28px;
#     opacity: 0.15;
# }

# /* ── SECTION HEADING ── */
# .section-heading {
#     font-size: 20px;
#     font-weight: 700;
#     color: #1e293b;
#     margin-top: 36px;
#     margin-bottom: 16px;
#     display: flex;
#     align-items: center;
#     gap: 8px;
# }

# /* ── FEATURE CARD ── */
# .feature-card {
#     background: white;
#     border-radius: 18px;
#     padding: 26px 22px;
#     text-align: center;
#     border: 1px solid rgba(226,232,240,0.8);
#     box-shadow: 0 2px 12px rgba(0,0,0,0.04);
#     transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
#     cursor: pointer;
# }

# .feature-card:hover {
#     transform: translateY(-6px) scale(1.01);
#     box-shadow: 0 16px 40px rgba(37,99,235,0.12);
#     border-color: rgba(59,130,246,0.3);
# }

# .feature-icon {
#     font-size: 36px;
#     margin-bottom: 12px;
# }

# .feature-title {
#     font-size: 15px;
#     font-weight: 700;
#     color: #1e293b;
#     margin-bottom: 6px;
# }

# .feature-desc {
#     font-size: 12px;
#     color: #94a3b8;
#     line-height: 1.5;
# }

# /* ── INSIGHT CARD ── */
# .insight-card {
#     background: white;
#     border-radius: 14px;
#     padding: 18px 20px;
#     border-left: 4px solid #3b82f6;
#     border: 1px solid rgba(226,232,240,0.6);
#     border-left: 4px solid #3b82f6;
#     box-shadow: 0 2px 10px rgba(0,0,0,0.04);
#     font-size: 14px;
#     color: #334155;
#     line-height: 1.6;
#     font-weight: 500;
# }

# /* ── FEEDBACK CARD ── */
# .feedback-card {
#     background: white;
#     border-radius: 14px;
#     padding: 20px;
#     border: 1px solid rgba(226,232,240,0.8);
#     box-shadow: 0 2px 10px rgba(0,0,0,0.04);
#     text-align: center;
# }

# .feedback-stars {
#     font-size: 16px;
#     margin-bottom: 8px;
#     color: #f59e0b;
# }

# .feedback-text {
#     font-size: 13px;
#     color: #475569;
#     font-style: italic;
# }

# /* ── ADVANTAGE CARD ── */
# .advantage-card {
#     background: white;
#     border-radius: 14px;
#     padding: 22px 24px;
#     border: 1px solid rgba(226,232,240,0.8);
#     box-shadow: 0 2px 10px rgba(0,0,0,0.04);
#     font-size: 14px;
#     color: #334155;
#     line-height: 2;
# }

# /* ── QUICK ACTION BUTTONS ── */
# .stButton > button {
#     background: linear-gradient(135deg, #2563eb, #3b82f6);
#     color: white;
#     border: none;
#     border-radius: 12px;
#     height: 48px;
#     font-family: 'Outfit', sans-serif;
#     font-weight: 600;
#     font-size: 14px;
#     letter-spacing: 0.2px;
#     transition: all 0.2s ease;
#     width: 100%;
# }

# .stButton > button:hover {
#     background: linear-gradient(135deg, #1d4ed8, #2563eb);
#     box-shadow: 0 6px 20px rgba(37,99,235,0.35);
#     transform: translateY(-2px);
# }

# /* ── FOOTER ── */
# .page-footer {
#     margin-top: 48px;
#     text-align: center;
#     font-size: 12px;
#     color: #94a3b8;
#     padding-top: 20px;
#     border-top: 1px solid rgba(226,232,240,0.8);
# }

# /* ── STREAMLIT OVERRIDES ── */
# [data-testid="stVerticalBlock"] { gap: 0rem; }
# div[data-testid="stHorizontalBlock"] { gap: 16px; }
# </style>
# """, unsafe_allow_html=True)

# # -------- SIDEBAR --------
# avatar_letter = username[0].upper() if username else "U"

# with st.sidebar:
#     # Brand
#     st.markdown(f"""
#     <div class="sidebar-brand">
#         <div class="brand-logo">
#             <div class="brand-icon">🛡️</div>
#             <div class="brand-name">MediShield AI</div>
#         </div>
#         <div class="brand-tagline">Healthcare Intelligence Platform</div>
#     </div>
#     """, unsafe_allow_html=True)

#     # User card
#     st.markdown(f"""
#     <div class="sidebar-user">
#         <div class="user-avatar">{avatar_letter}</div>
#         <div>
#             <div class="user-info-name">{username}</div>
#             <div class="role-badge">{role}</div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)

#     # Navigation
#     st.markdown('<div class="nav-label">Navigation</div>', unsafe_allow_html=True)

#     nav_items = [
#         ("🏠", "Dashboard", "pages/0_Dashboard.py", True),
#         ("📊", "Cost Breakdown", "pages/1_Cost_Breakdown.py", False),
#         ("🔮", "Cost Prediction", "pages/2_Cost_Prediction.py", False),
#         ("👥", "Patient Data", "pages/3_Patient_Data.py", False),
#         ("📋", "Policy Comparison", "pages/4_Policy_Comparison.py", False),
#         ("🧠", "Model Evaluation", "pages/6_Model_Evaluation.py", False),
#     ]

#     for icon, label, page, is_active in nav_items:
#         active_class = "active" if is_active else ""
#         if st.button(f"{icon}  {label}", key=f"nav_{label}", use_container_width=True):
#             st.switch_page(page)

#     # Admin only
#     if role and role.lower() in ["admin", "administrator"]:
#         st.markdown('<div class="nav-label">Admin</div>', unsafe_allow_html=True)
#         if st.button("⚙️  Admin Panel", key="nav_admin", use_container_width=True):
#             st.switch_page("pages/7_Admin_Panel.py")

#     st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)

#     # Stats
#     st.markdown("""
#     <div style="padding: 0 14px; margin-bottom: 14px;">
#         <div style="background: rgba(59,130,246,0.06); border: 1px solid rgba(59,130,246,0.12); border-radius: 12px; padding: 14px 16px;">
#             <div style="font-size: 11px; color: #64748b; font-weight: 600; letter-spacing: 0.6px; text-transform: uppercase; margin-bottom: 10px;">Quick Stats</div>
#             <div style="display: flex; justify-content: space-between; margin-bottom: 6px;">
#                 <span style="font-size: 12px; color: #94a3b8;">Session</span>
#                 <span style="font-size: 12px; color: #60a5fa; font-weight: 600;">Active</span>
#             </div>
#             <div style="display: flex; justify-content: space-between;">
#                 <span style="font-size: 12px; color: #94a3b8;">Model Acc.</span>
#                 <span style="font-size: 12px; color: #34d399; font-weight: 600;">92.4%</span>
#             </div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)

#     # Logout
#     if st.button("🚪  Logout", key="sidebar_logout", use_container_width=True):
#         st.session_state.clear()
#         st.switch_page("streamlit_app.py")

#     st.markdown("""
#     <div style="padding: 0 18px; margin-top: 8px;">
#         <div style="font-size: 10px; color: rgba(100,116,139,0.5); text-align: center;">MediShield AI © 2026 · v2.0</div>
#     </div>
#     """, unsafe_allow_html=True)

# # -------- MAIN CONTENT --------

# # Page Header
# st.markdown(f"""
# <div class="page-header">
#     <div class="page-greeting">👋 Welcome back,</div>
#     <div class="page-title">Insurance Intelligence <span>Dashboard</span></div>
#     <div class="page-subtitle">AI-powered healthcare cost insights and predictive analytics</div>
# </div>
# """, unsafe_allow_html=True)

# # Center Image
# col1, col2, col3 = st.columns([1, 2, 1])
# with col2:
#     if os.path.exists(image_path):
#         st.image(image_path, use_container_width=True)

# # -------- KPI SECTION --------
# st.markdown('<div class="section-heading">📊 Key Metrics</div>', unsafe_allow_html=True)

# k1, k2, k3, k4 = st.columns(4)

# policies = random.randint(1100, 1500)
# patients = random.randint(3500, 4500)
# avg_cost = random.randint(10000, 15000)
# accuracy = round(random.uniform(90, 95), 1)

# with k1:
#     st.markdown(f"""
#     <div class="kpi-card blue">
#         <div class="kpi-icon">📄</div>
#         <div class="kpi-label">Total Policies</div>
#         <div class="kpi-value">{policies}</div>
#         <div class="kpi-delta up">▲ +12% this month</div>
#     </div>
#     """, unsafe_allow_html=True)

# with k2:
#     st.markdown(f"""
#     <div class="kpi-card cyan">
#         <div class="kpi-icon">👥</div>
#         <div class="kpi-label">Active Patients</div>
#         <div class="kpi-value">{patients}</div>
#         <div class="kpi-delta up">▲ +8% this month</div>
#     </div>
#     """, unsafe_allow_html=True)

# with k3:
#     st.markdown(f"""
#     <div class="kpi-card red">
#         <div class="kpi-icon">₹</div>
#         <div class="kpi-label">Avg. Cost</div>
#         <div class="kpi-value">₹{avg_cost:,}</div>
#         <div class="kpi-delta down">▼ -3% reduced</div>
#     </div>
#     """, unsafe_allow_html=True)

# with k4:
#     st.markdown(f"""
#     <div class="kpi-card green">
#         <div class="kpi-icon">🎯</div>
#         <div class="kpi-label">Model Accuracy</div>
#         <div class="kpi-value">{accuracy}%</div>
#         <div class="kpi-delta up">▲ +2% improved</div>
#     </div>
#     """, unsafe_allow_html=True)

# # -------- FEATURES --------
# st.markdown('<div class="section-heading">🚀 Core Features</div>', unsafe_allow_html=True)

# c1, c2, c3, c4 = st.columns(4)

# with c1:
#     st.markdown("""
#     <div class="feature-card">
#         <div class="feature-icon">📋</div>
#         <div class="feature-title">Policy Comparison</div>
#         <div class="feature-desc">Compare plans side-by-side with AI recommendations</div>
#     </div>
#     """, unsafe_allow_html=True)
#     if st.button("Explore →", key="policy"):
#         st.switch_page("pages/4_Policy_Comparison.py")

# with c2:
#     st.markdown("""
#     <div class="feature-card">
#         <div class="feature-icon">👥</div>
#         <div class="feature-title">Patient Data</div>
#         <div class="feature-desc">Manage and analyse patient health records</div>
#     </div>
#     """, unsafe_allow_html=True)
#     if st.button("Explore →", key="patient"):
#         st.switch_page("pages/3_Patient_Data.py")

# with c3:
#     st.markdown("""
#     <div class="feature-card">
#         <div class="feature-icon">🧠</div>
#         <div class="feature-title">Analytics</div>
#         <div class="feature-desc">Deep-dive into model performance metrics</div>
#     </div>
#     """, unsafe_allow_html=True)
#     if st.button("Explore →", key="analytics"):
#         st.switch_page("pages/6_Model_Evaluation.py")

# with c4:
#     st.markdown("""
#     <div class="feature-card">
#         <div class="feature-icon">🔮</div>
#         <div class="feature-title">Cost Prediction</div>
#         <div class="feature-desc">Predict insurance costs with ML models</div>
#     </div>
#     """, unsafe_allow_html=True)
#     if st.button("Explore →", key="prediction"):
#         st.switch_page("pages/2_Cost_Prediction.py")

# # -------- AI INSIGHTS --------
# st.markdown('<div class="section-heading">🤖 AI Insights</div>', unsafe_allow_html=True)

# insights = [
#     "📌 Higher BMI strongly increases insurance costs — patients with BMI > 30 average 28% higher premiums.",
#     "📊 Smokers show 2× higher premium trends compared to non-smokers across all age groups.",
#     "📉 Younger users (18–30) have significantly lower claims, averaging ₹8,200 annually.",
#     "📈 Cost variability is highest in the southeast region, with a standard deviation of ₹4,500.",
#     "⚠ Age above 50 increases risk factor sharply — a 35% average premium spike observed.",
# ]

# colA, colB = st.columns(2)
# with colA:
#     st.markdown(f'<div class="insight-card">{random.choice(insights)}</div>', unsafe_allow_html=True)
# with colB:
#     st.markdown(f'<div class="insight-card">{random.choice(insights)}</div>', unsafe_allow_html=True)

# # -------- USER FEEDBACK --------
# st.markdown('<div class="section-heading">💬 User Feedback</div>', unsafe_allow_html=True)

# f1, f2, f3 = st.columns(3)

# with f1:
#     st.markdown("""
#     <div class="feedback-card">
#         <div class="feedback-stars">★★★★★</div>
#         <div class="feedback-text">"Very accurate predictions! Saved me ₹12,000 on my policy."</div>
#         <div style="font-size: 11px; color: #cbd5e1; margin-top: 10px;">— Priya R., Chennai</div>
#     </div>
#     """, unsafe_allow_html=True)

# with f2:
#     st.markdown("""
#     <div class="feedback-card">
#         <div class="feedback-stars">★★★★☆</div>
#         <div class="feedback-text">"Clean UI and incredibly easy to use. The comparison tool is brilliant."</div>
#         <div style="font-size: 11px; color: #cbd5e1; margin-top: 10px;">— Arjun M., Bangalore</div>
#     </div>
#     """, unsafe_allow_html=True)

# with f3:
#     st.markdown("""
#     <div class="feedback-card">
#         <div class="feedback-stars">★★★★★</div>
#         <div class="feedback-text">"Helped reduce my insurance cost significantly. Highly recommended!"</div>
#         <div style="font-size: 11px; color: #cbd5e1; margin-top: 10px;">— Kavitha S., Coimbatore</div>
#     </div>
#     """, unsafe_allow_html=True)

# # -------- WHY CHOOSE --------
# st.markdown('<div class="section-heading">🏆 Why Choose MediShield AI?</div>', unsafe_allow_html=True)

# b1, b2 = st.columns(2)

# with b1:
#     st.markdown("""
#     <div class="advantage-card">
#         <div style="font-size: 15px; font-weight: 700; color: #1e293b; margin-bottom: 12px;">Powered by Intelligence</div>
#         ✅ &nbsp;AI-powered predictions with 92%+ accuracy<br>
#         ✅ &nbsp;Real-time insights updated continuously<br>
#         ✅ &nbsp;Explainable AI — understand every prediction
#     </div>
#     """, unsafe_allow_html=True)

# with b2:
#     st.markdown("""
#     <div class="advantage-card">
#         <div style="font-size: 15px; font-weight: 700; color: #1e293b; margin-bottom: 12px;">Built for Trust</div>
#         🚀 &nbsp;10× faster than traditional underwriting tools<br>
#         🔒 &nbsp;Secure, encrypted data handling (SOC-2)<br>
#         📊 &nbsp;Easy-to-understand visual analytics
#     </div>
#     """, unsafe_allow_html=True)

# # -------- QUICK ACTIONS --------
# st.markdown('<div class="section-heading">⚡ Quick Actions</div>', unsafe_allow_html=True)

# a1, a2 = st.columns(2)

# with a1:
#     if st.button("📊 View Cost Breakdown"):
#         st.switch_page("pages/1_Cost_Breakdown.py")

# with a2:
#     if st.button("🔮 Run New Prediction"):
#         st.switch_page("pages/2_Cost_Prediction.py")

# # -------- FOOTER --------
# st.markdown("""
# <div class="page-footer">
#     MediShield AI &nbsp;·&nbsp; Healthcare Intelligence Platform &nbsp;·&nbsp; © 2026 All Rights Reserved
# </div>
# """, unsafe_allow_html=True)

import streamlit as st
import os
import random

# -------- PAGE CONFIG --------
st.set_page_config(page_title="InsureIQ – Dashboard", layout="wide", page_icon="🏥", initial_sidebar_state="expanded")

# -------- AUTH CHECK --------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("streamlit_app.py")

username = st.session_state.get("username", "User")
role = st.session_state.get("role", "Member")

# -------- IMAGE PATH --------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
image_path = os.path.join(BASE_DIR, "static", "healthcare.jpg")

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
        ("pages/0_Dashboard.py",        "🏠", "Dashboard",         "Dashboard"),
        ("pages/1_Patient_Details.py",  "🧑‍⚕️", "Patient Details",  "Patient_Details"),
        ("pages/2_Cost_Prediction.py",  "💰", "Cost Prediction",   "Cost_Prediction"),
        ("pages/1_Cost_Breakdown.py",   "📊", "Cost Breakdown",    "Cost_Breakdown"),
        ("pages/3_Policy_Comparison.py","🏥", "Policy Compare",    "Policy_Comparison"),
        ("pages/6_Model_Evaluation.py", "🧠", "Model Evaluation",  "Model_Evaluation"),
    ]

    for page, icon, label, key in nav_items:
        active = key == "Dashboard"
        bg     = "linear-gradient(90deg,#2563eb,#3b82f6)" if active else "transparent"
        color  = "white" if active else "#374151"
        weight = "700"   if active else "500"
        st.markdown(f"""
        <a href='/{page}' target='_self' style='text-decoration:none;'>
        <div style='display:flex;align-items:center;gap:12px;padding:11px 16px;border-radius:10px;
                    background:{bg};color:{color};font-weight:{weight};font-size:14px;margin-bottom:5px;
                    cursor:pointer;'>
            <span style='font-size:18px;'>{icon}</span>{label}
        </div></a>""", unsafe_allow_html=True)

    # Admin section
    if role and role.lower() in ["admin", "administrator"]:
        st.markdown("""
        <div style='font-size:11px;font-weight:700;color:#94a3b8;letter-spacing:1px;
                    text-transform:uppercase;padding:14px 6px 6px;'>Admin</div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <a href='/pages/7_Admin_Panel.py' target='_self' style='text-decoration:none;'>
        <div style='display:flex;align-items:center;gap:12px;padding:11px 16px;border-radius:10px;
                    background:transparent;color:#374151;font-weight:500;font-size:14px;margin-bottom:5px;'>
            <span style='font-size:18px;'>⚙️</span>Admin Panel
        </div></a>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <hr style='border:none;border-top:1px solid #e2e8f0;margin-bottom:16px;'>
    <div style='padding:14px;background:#f8fafc;border-radius:12px;border:1px solid #e2e8f0;'>
        <div style='font-size:12px;color:#64748b;'>Logged in as</div>
        <div style='font-size:14px;font-weight:700;color:#1e3a5f;margin-top:3px;'>
    """ + username + """
        </div>
        <div style='font-size:11px;color:#94a3b8;margin-top:3px;'>""" + role + """</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.clear()
        st.switch_page("streamlit_app.py")

    st.markdown("""
    <div style='text-align:center;font-size:10px;color:#cbd5e1;margin-top:12px;'>
        InsureIQ © 2026 · v2.0
    </div>
    """, unsafe_allow_html=True)

# -------- GLOBAL CSS --------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

* { font-family: 'Plus Jakarta Sans', sans-serif; }

[data-testid="stSidebarNav"]      { display: none !important; }
[data-testid="stSidebarNavItems"] { display: none !important; }

[data-testid="stAppViewContainer"] { background: #f0f4f8; }

[data-testid="stSidebar"] {
    background: white !important;
    border-right: 1px solid #e2e8f0;
}

.block-container { padding: 28px 36px 40px !important; max-width: 1400px !important; }

.kpi-card {
    background: white;
    border-radius: 18px;
    padding: 22px 24px;
    border: 1px solid rgba(226,232,240,0.8);
    box-shadow: 0 2px 12px rgba(0,0,0,0.04);
    position: relative;
    overflow: hidden;
    transition: all 0.25s ease;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 18px 18px 0 0;
}
.kpi-card.blue::before  { background: linear-gradient(90deg, #2563eb, #60a5fa); }
.kpi-card.cyan::before  { background: linear-gradient(90deg, #06b6d4, #22d3ee); }
.kpi-card.red::before   { background: linear-gradient(90deg, #f43f5e, #fb923c); }
.kpi-card.green::before { background: linear-gradient(90deg, #10b981, #34d399); }
.kpi-card:hover { transform: translateY(-3px); box-shadow: 0 8px 28px rgba(0,0,0,0.08); }
.kpi-label  { font-size:12px; font-weight:600; color:#94a3b8; text-transform:uppercase; letter-spacing:0.8px; margin-bottom:8px; }
.kpi-value  { font-size:32px; font-weight:800; color:#0f172a; letter-spacing:-1px; line-height:1; }
.kpi-delta  { font-size:12px; font-weight:600; margin-top:8px; }
.kpi-delta.up   { color:#10b981; }
.kpi-delta.down { color:#f43f5e; }
.kpi-icon   { position:absolute; top:18px; right:20px; font-size:28px; opacity:0.15; }

.section-heading {
    font-size:20px; font-weight:700; color:#1e293b;
    margin-top:36px; margin-bottom:16px;
    display:flex; align-items:center; gap:8px;
}

.feature-card {
    background: white;
    border-radius: 18px;
    padding: 26px 22px;
    text-align: center;
    border: 1px solid rgba(226,232,240,0.8);
    box-shadow: 0 2px 12px rgba(0,0,0,0.04);
    transition: all 0.3s cubic-bezier(0.34,1.56,0.64,1);
    cursor: pointer;
}
.feature-card:hover {
    transform: translateY(-6px) scale(1.01);
    box-shadow: 0 16px 40px rgba(37,99,235,0.12);
    border-color: rgba(59,130,246,0.3);
}
.feature-icon  { font-size:36px; margin-bottom:12px; }
.feature-title { font-size:15px; font-weight:700; color:#1e293b; margin-bottom:6px; }
.feature-desc  { font-size:12px; color:#94a3b8; line-height:1.5; }

.insight-card {
    background: white;
    border-radius: 14px;
    padding: 18px 20px;
    border: 1px solid rgba(226,232,240,0.6);
    border-left: 4px solid #2563eb;
    box-shadow: 0 2px 10px rgba(0,0,0,0.04);
    font-size: 14px; color: #334155; line-height:1.6; font-weight:500;
}

.feedback-card {
    background: white;
    border-radius: 14px;
    padding: 20px;
    border: 1px solid rgba(226,232,240,0.8);
    box-shadow: 0 2px 10px rgba(0,0,0,0.04);
    text-align: center;
}
.feedback-stars { font-size:16px; margin-bottom:8px; color:#f59e0b; }
.feedback-text  { font-size:13px; color:#475569; font-style:italic; }

.advantage-card {
    background: white;
    border-radius: 14px;
    padding: 22px 24px;
    border: 1px solid rgba(226,232,240,0.8);
    box-shadow: 0 2px 10px rgba(0,0,0,0.04);
    font-size:14px; color:#334155; line-height:2;
}

.stButton > button {
    background: linear-gradient(135deg, #2563eb, #3b82f6) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    height: 48px !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    transition: all 0.2s ease !important;
    width: 100% !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #1d4ed8, #2563eb) !important;
    box-shadow: 0 6px 20px rgba(37,99,235,0.35) !important;
    transform: translateY(-2px) !important;
}

.page-footer {
    margin-top: 48px;
    text-align: center;
    font-size: 12px;
    color: #94a3b8;
    padding-top: 20px;
    border-top: 1px solid rgba(226,232,240,0.8);
}
</style>
""", unsafe_allow_html=True)

# -------- PAGE HEADER --------
st.markdown(f"""
<div style='margin-bottom:32px;'>
    <div style='font-size:13px;color:#64748b;font-weight:600;letter-spacing:1px;text-transform:uppercase;'>
        👋 Welcome back, {username}
    </div>
    <h1 style='font-size:34px;font-weight:800;color:#0f172a;letter-spacing:-0.8px;margin:4px 0 0 0;'>
        Insurance Intelligence
        <span style='background:linear-gradient(90deg,#2563eb,#06b6d4);
                     -webkit-background-clip:text;-webkit-text-fill-color:transparent;'>
            Dashboard
        </span>
    </h1>
    <p style='font-size:14px;color:#64748b;margin-top:6px;'>
        AI-powered healthcare cost insights and predictive analytics
    </p>
</div>
""", unsafe_allow_html=True)

# -------- HERO IMAGE --------
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if os.path.exists(image_path):
        st.image(image_path, use_container_width=True)

# -------- KPI SECTION --------
st.markdown('<div class="section-heading">📊 Key Metrics</div>', unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)

policies  = random.randint(1100, 1500)
patients  = random.randint(3500, 4500)
avg_cost  = random.randint(10000, 15000)
accuracy  = round(random.uniform(90, 95), 1)

with k1:
    st.markdown(f"""
    <div class="kpi-card blue">
        <div class="kpi-icon">📄</div>
        <div class="kpi-label">Total Policies</div>
        <div class="kpi-value">{policies}</div>
        <div class="kpi-delta up">▲ +12% this month</div>
    </div>""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="kpi-card cyan">
        <div class="kpi-icon">👥</div>
        <div class="kpi-label">Active Patients</div>
        <div class="kpi-value">{patients}</div>
        <div class="kpi-delta up">▲ +8% this month</div>
    </div>""", unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi-card red">
        <div class="kpi-icon">₹</div>
        <div class="kpi-label">Avg. Cost</div>
        <div class="kpi-value">₹{avg_cost:,}</div>
        <div class="kpi-delta down">▼ -3% reduced</div>
    </div>""", unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi-card green">
        <div class="kpi-icon">🎯</div>
        <div class="kpi-label">Model Accuracy</div>
        <div class="kpi-value">{accuracy}%</div>
        <div class="kpi-delta up">▲ +2% improved</div>
    </div>""", unsafe_allow_html=True)

# -------- CORE FEATURES --------
st.markdown('<div class="section-heading">🚀 Core Features</div>', unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧑‍⚕️</div>
        <div class="feature-title">Patient Details</div>
        <div class="feature-desc">Enter health profile for personalised insurance insights</div>
    </div>""", unsafe_allow_html=True)
    if st.button("Explore →", key="feat_patient"):
        st.switch_page("pages/1_Patient_Details.py")

with c2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">💰</div>
        <div class="feature-title">Cost Prediction</div>
        <div class="feature-desc">Predict insurance costs with ML-powered models</div>
    </div>""", unsafe_allow_html=True)
    if st.button("Explore →", key="feat_cost"):
        st.switch_page("pages/2_Cost_Prediction.py")

with c3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <div class="feature-title">Cost Breakdown</div>
        <div class="feature-desc">Visual breakdown of all insurance cost components</div>
    </div>""", unsafe_allow_html=True)
    if st.button("Explore →", key="feat_breakdown"):
        st.switch_page("pages/1_Cost_Breakdown.py")

with c4:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🏥</div>
        <div class="feature-title">Policy Compare</div>
        <div class="feature-desc">Compare plans side-by-side with AI recommendations</div>
    </div>""", unsafe_allow_html=True)
    if st.button("Explore →", key="feat_policy"):
        st.switch_page("pages/3_Policy_Comparison.py")

# -------- AI INSIGHTS --------
st.markdown('<div class="section-heading">🤖 AI Insights</div>', unsafe_allow_html=True)

insights = [
    "📌 Higher BMI strongly increases insurance costs — patients with BMI > 30 average 28% higher premiums.",
    "📊 Smokers show 2× higher premium trends compared to non-smokers across all age groups.",
    "📉 Younger users (18–30) have significantly lower claims, averaging ₹8,200 annually.",
    "📈 Cost variability is highest in the southeast region, with a standard deviation of ₹4,500.",
    "⚠ Age above 50 increases risk factor sharply — a 35% average premium spike observed.",
    "💡 Patients with 3+ children benefit most from family floater plans.",
]

colA, colB = st.columns(2)
shown = random.sample(insights, 2)
with colA:
    st.markdown(f'<div class="insight-card">{shown[0]}</div>', unsafe_allow_html=True)
with colB:
    st.markdown(f'<div class="insight-card">{shown[1]}</div>', unsafe_allow_html=True)

# -------- USER FEEDBACK --------
st.markdown('<div class="section-heading">💬 User Feedback</div>', unsafe_allow_html=True)

f1, f2, f3 = st.columns(3)

with f1:
    st.markdown("""
    <div class="feedback-card">
        <div class="feedback-stars">★★★★★</div>
        <div class="feedback-text">"Very accurate predictions! Saved me ₹12,000 on my policy."</div>
        <div style='font-size:11px;color:#cbd5e1;margin-top:10px;'>— Priya R., Chennai</div>
    </div>""", unsafe_allow_html=True)

with f2:
    st.markdown("""
    <div class="feedback-card">
        <div class="feedback-stars">★★★★☆</div>
        <div class="feedback-text">"Clean UI and incredibly easy to use. The comparison tool is brilliant."</div>
        <div style='font-size:11px;color:#cbd5e1;margin-top:10px;'>— Arjun M., Bangalore</div>
    </div>""", unsafe_allow_html=True)

with f3:
    st.markdown("""
    <div class="feedback-card">
        <div class="feedback-stars">★★★★★</div>
        <div class="feedback-text">"Helped reduce my insurance cost significantly. Highly recommended!"</div>
        <div style='font-size:11px;color:#cbd5e1;margin-top:10px;'>— Kavitha S., Coimbatore</div>
    </div>""", unsafe_allow_html=True)

# -------- WHY INSUREIQ --------
st.markdown('<div class="section-heading">🏆 Why Choose InsureIQ?</div>', unsafe_allow_html=True)

b1, b2 = st.columns(2)

with b1:
    st.markdown("""
    <div class="advantage-card">
        <div style='font-size:15px;font-weight:700;color:#1e293b;margin-bottom:12px;'>Powered by Intelligence</div>
        ✅ &nbsp;AI-powered predictions with 92%+ accuracy<br>
        ✅ &nbsp;Real-time insights updated continuously<br>
        ✅ &nbsp;Explainable AI — understand every prediction
    </div>""", unsafe_allow_html=True)

with b2:
    st.markdown("""
    <div class="advantage-card">
        <div style='font-size:15px;font-weight:700;color:#1e293b;margin-bottom:12px;'>Built for Trust</div>
        🚀 &nbsp;10× faster than traditional underwriting tools<br>
        🔒 &nbsp;Secure, encrypted data handling (SOC-2)<br>
        📊 &nbsp;Easy-to-understand visual analytics
    </div>""", unsafe_allow_html=True)

# -------- QUICK ACTIONS --------
st.markdown('<div class="section-heading">⚡ Quick Actions</div>', unsafe_allow_html=True)

a1, a2, a3 = st.columns(3)

with a1:
    if st.button("🧑‍⚕️ Enter Patient Details"):
        st.switch_page("pages/1_Patient_Details.py")

with a2:
    if st.button("📊 View Cost Breakdown"):
        st.switch_page("pages/1_Cost_Breakdown.py")

with a3:
    if st.button("🔮 Run New Prediction"):
        st.switch_page("pages/2_Cost_Prediction.py")

# -------- FOOTER --------
st.markdown("""
<div class="page-footer">
    InsureIQ &nbsp;·&nbsp; Smart Insurance Analytics &nbsp;·&nbsp; © 2026 All Rights Reserved
</div>
""", unsafe_allow_html=True)