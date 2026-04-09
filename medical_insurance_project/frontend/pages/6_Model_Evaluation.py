import streamlit as st
import pandas as pd
import os
import sys
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import warnings
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder
import xgboost as xgb

# -------- PAGE CONFIG --------
st.set_page_config(page_title="Model Evaluation – InsureIQ", layout="wide", page_icon="🧠")

# -------- AUTH --------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("streamlit_app.py")
    st.stop()

username = st.session_state.get("username", "User")
role     = st.session_state.get("role", "user")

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
        ("6_Model_Evaluation.py",  "🧠",  "Model Evaluation", True),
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
    <div style='padding:14px;background:#f8fafc;border-radius:12px;border:1px solid #e2e8f0;'>
        <div style='font-size:12px;color:#64748b;'>Logged in as</div>
        <div style='font-size:14px;font-weight:700;color:#1e3a5f;margin-top:3px;'>{username}</div>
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

.kpi-card {
    background: white; border-radius: 16px; padding: 22px 24px;
    border: 1px solid #e2e8f0; box-shadow: 0 2px 12px rgba(0,0,0,0.04);
    position: relative; overflow: hidden; transition: all 0.2s;
}
.kpi-card::before {
    content:''; position:absolute; top:0; left:0; right:0;
    height:3px; border-radius:16px 16px 0 0;
}
.kpi-card.blue::before   { background: linear-gradient(90deg,#2563eb,#60a5fa); }
.kpi-card.cyan::before   { background: linear-gradient(90deg,#06b6d4,#22d3ee); }
.kpi-card.green::before  { background: linear-gradient(90deg,#10b981,#34d399); }
.kpi-card.purple::before { background: linear-gradient(90deg,#8b5cf6,#a78bfa); }
.kpi-card:hover { transform: translateY(-3px); box-shadow: 0 8px 28px rgba(0,0,0,0.08); }
.kpi-label { font-size:12px; font-weight:600; color:#94a3b8; text-transform:uppercase; letter-spacing:0.8px; margin-bottom:8px; }
.kpi-value { font-size:28px; font-weight:800; color:#1e3a5f; letter-spacing:-1px; }
.kpi-sub   { font-size:12px; color:#64748b; margin-top:6px; }
.kpi-icon  { position:absolute; top:18px; right:20px; font-size:26px; opacity:0.12; }

.winner-card {
    background: linear-gradient(135deg,#1e3a5f,#2563eb,#0369a1);
    border-radius: 20px; padding: 28px 32px; color: white;
    margin-bottom: 24px; position: relative; overflow: hidden;
}
.winner-card::before {
    content:''; position:absolute; top:-30px; right:-30px;
    width:150px; height:150px; background:rgba(255,255,255,0.04); border-radius:50%;
}

.section-heading { font-size:19px; font-weight:700; color:#1e293b; margin:32px 0 14px; }

.section-card {
    background: white; border-radius: 18px; padding: 24px 26px;
    border: 1px solid #e2e8f0; box-shadow: 0 2px 12px rgba(0,0,0,0.04); margin-bottom:20px;
}
.section-card-title { font-size:15px; font-weight:700; color:#1e293b; margin-bottom:3px; }
.section-card-sub   { font-size:12px; color:#94a3b8; margin-bottom:14px; }

.insight-strip {
    background:white; border-radius:12px; padding:14px 18px;
    border-left:4px solid #2563eb;
    border-top:1px solid #e2e8f0; border-right:1px solid #e2e8f0; border-bottom:1px solid #e2e8f0;
    font-size:13px; color:#334155; line-height:1.6; margin-bottom:10px;
}
.insight-strip.green  { border-left-color:#10b981; }
.insight-strip.yellow { border-left-color:#f59e0b; }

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

# ========== HELPERS ==========
def build_features(frame):
    f = frame[["age","sex","bmi","children","smoker","region"]].copy()
    f["bmi_squared"]      = f["bmi"] ** 2
    f["age_squared"]      = f["age"] ** 2
    f["bmi_smoker"]       = f["bmi"] * f["smoker"]
    f["age_smoker"]       = f["age"] * f["smoker"]
    f["children_squared"] = f["children"] ** 2
    f["age_bmi"]          = f["age"] * f["bmi"]
    return f

@st.cache_data
def load_and_evaluate():
    base_dir  = os.path.dirname(__file__)
    file_path = os.path.join(base_dir, "..", "..", "backend", "data", "medical_insurance_200k_dataset.csv")
    if not os.path.exists(file_path):
        st.error("❌ Dataset not found. Check backend/data path.")
        st.stop()

    df = pd.read_csv(file_path)
    df["sex"]    = LabelEncoder().fit_transform(df["sex"])
    df["smoker"] = LabelEncoder().fit_transform(df["smoker"])
    df["region"] = LabelEncoder().fit_transform(df["region"])

    X = build_features(df)
    y = df["charges"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model_defs = {
        "Random Forest":     RandomForestRegressor(n_estimators=200, max_depth=12, random_state=42),
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=120, learning_rate=0.05, max_depth=4, random_state=42),
        "XGBoost":           xgb.XGBRegressor(n_estimators=400, learning_rate=0.05, max_depth=6,
                                               subsample=0.8, colsample_bytree=0.8, random_state=42,
                                               tree_method="hist", objective="reg:squarederror"),
    }

    rows = []; fitted = {}
    for name, model in model_defs.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        fitted[name] = (model, X_test, y_test, preds)
        rows.append({
            "Model": name,
            "R²":     round(r2_score(y_test, preds), 4),
            "MAE":    round(mean_absolute_error(y_test, preds), 2),
            "RMSE":   round(mean_squared_error(y_test, preds) ** 0.5, 2),
            "MAPE %": round(np.mean(np.abs((y_test - preds) / y_test)) * 100, 2),
        })
    return pd.DataFrame(rows).sort_values("R²", ascending=False), fitted, X_train, X_test, y_train, y_test

# ========== MAIN ==========
st.markdown("""
<div style='margin-bottom:6px;'>
    <div style='font-size:12px;color:#64748b;font-weight:600;letter-spacing:1px;text-transform:uppercase;'>Machine Learning</div>
    <h1 style='font-size:32px;font-weight:800;color:#1e3a5f;margin:4px 0;'>🧠 Model Evaluation</h1>
    <p style='color:#64748b;font-size:14px;margin-top:4px;'>Compare ML models — feature importance, residuals, cross-validation & full benchmarks</p>
</div>
""", unsafe_allow_html=True)

with st.spinner("🧠 Training & evaluating models — please wait..."):
    results, fitted_models, X_train, X_test, y_train, y_test = load_and_evaluate()

best = results.iloc[0]
BG = "rgba(0,0,0,0)"; F = "Plus Jakarta Sans"; FC = "#1e293b"
COLORS = ["#2563eb","#06b6d4","#8b5cf6"]
medal  = {"Random Forest":"🥈","Gradient Boosting":"🥉","XGBoost":"🥇"}

# WINNER CARD
st.markdown(f"""
<div class="winner-card">
    <div style='font-size:11px;color:rgba(186,230,253,0.7);font-weight:600;letter-spacing:1px;text-transform:uppercase;margin-bottom:8px;'>🏆 Top Performing Model</div>
    <div style='display:flex;align-items:center;gap:14px;margin-bottom:14px;'>
        <div style='font-size:38px;'>{medal.get(best['Model'],'🏆')}</div>
        <div>
            <div style='font-size:24px;font-weight:800;color:white;'>{best['Model']}</div>
            <div style='font-size:13px;color:rgba(186,230,253,0.7);'>Recommended for production deployment</div>
        </div>
    </div>
    <div style='display:flex;gap:16px;flex-wrap:wrap;'>
        <div style='background:rgba(255,255,255,0.1);border-radius:10px;padding:12px 20px;text-align:center;'>
            <div style='font-size:10px;color:rgba(186,230,253,0.7);text-transform:uppercase;letter-spacing:1px;'>R² Score</div>
            <div style='font-size:22px;font-weight:800;color:white;'>{best['R²']}</div>
        </div>
        <div style='background:rgba(255,255,255,0.1);border-radius:10px;padding:12px 20px;text-align:center;'>
            <div style='font-size:10px;color:rgba(186,230,253,0.7);text-transform:uppercase;letter-spacing:1px;'>MAE</div>
            <div style='font-size:22px;font-weight:800;color:white;'>₹{best['MAE']:,.0f}</div>
        </div>
        <div style='background:rgba(255,255,255,0.1);border-radius:10px;padding:12px 20px;text-align:center;'>
            <div style='font-size:10px;color:rgba(186,230,253,0.7);text-transform:uppercase;letter-spacing:1px;'>RMSE</div>
            <div style='font-size:22px;font-weight:800;color:white;'>₹{best['RMSE']:,.0f}</div>
        </div>
        <div style='background:rgba(255,255,255,0.1);border-radius:10px;padding:12px 20px;text-align:center;'>
            <div style='font-size:10px;color:rgba(186,230,253,0.7);text-transform:uppercase;letter-spacing:1px;'>MAPE</div>
            <div style='font-size:22px;font-weight:800;color:white;'>{best['MAPE %']:.1f}%</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# KPI ROW
k1, k2, k3, k4 = st.columns(4)
for col, cls, icon, label, val, sub in [
    (k1, "blue",   "📈", "Best R² Score",  str(best['R²']),            "Variance explained"),
    (k2, "green",  "📉", "Lowest MAE",     f"₹{best['MAE']:,.0f}",      "Mean abs. error"),
    (k3, "cyan",   "🎯", "Best MAPE",      f"{best['MAPE %']:.1f}%",    "Mean abs. % error"),
    (k4, "purple", "🤖", "Models Trained", "3",                          "RF · GB · XGBoost"),
]:
    col.markdown(f"""
    <div class="kpi-card {cls}">
        <div class="kpi-icon">{icon}</div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{val}</div>
        <div class="kpi-sub">{sub}</div>
    </div>""", unsafe_allow_html=True)

# TABS
st.markdown('<div class="section-heading">🔬 Detailed Analysis</div>', unsafe_allow_html=True)
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Model Comparison","🔍 Feature Importance","📈 Residuals","🔁 Cross-Validation","📋 Full Results"])

with tab1:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-card-title">Side-by-Side Metric Comparison</div><div class="section-card-sub">Compare R², MAE, RMSE and MAPE across all three models</div>', unsafe_allow_html=True)
    cA, cB = st.columns(2)
    with cA:
        fig_r2 = go.Figure(go.Bar(x=results["Model"], y=results["R²"],
                                   text=results["R²"], textposition="outside",
                                   marker=dict(color=COLORS, line=dict(width=0)), width=0.5))
        fig_r2.update_layout(title="R² Score (higher = better)", height=300,
                              paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                              yaxis=dict(range=[0.8,1.0], showgrid=True, gridcolor="#f1f5f9"),
                              xaxis=dict(showgrid=False), margin=dict(t=40,b=10,l=10,r=10))
        st.plotly_chart(fig_r2, use_container_width=True)
    with cB:
        fig_err = go.Figure()
        fig_err.add_trace(go.Bar(name="MAE",  x=results["Model"], y=results["MAE"],  marker_color="#2563eb", width=0.25))
        fig_err.add_trace(go.Bar(name="RMSE", x=results["Model"], y=results["RMSE"], marker_color="#06b6d4", width=0.25))
        fig_err.update_layout(title="Error Metrics (lower = better)", barmode="group", height=300,
                               paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                               yaxis=dict(showgrid=True, gridcolor="#f1f5f9"),
                               xaxis=dict(showgrid=False), margin=dict(t=40,b=10,l=10,r=10),
                               legend=dict(orientation="h", x=0.5, xanchor="center", y=1.1))
        st.plotly_chart(fig_err, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-card-title">Feature Importance Analysis</div><div class="section-card-sub">Which inputs drive insurance cost predictions the most?</div>', unsafe_allow_html=True)
    sel_fi = st.selectbox("Select model:", list(fitted_models.keys()), key="fi_model")
    model_obj, _, _, _ = fitted_models[sel_fi]
    feat_names = ["age","sex","bmi","children","smoker","region","bmi_squared","age_squared","bmi_smoker","age_smoker","children_squared","age_bmi"]
    fi_df = pd.DataFrame({"Feature": feat_names, "Importance": model_obj.feature_importances_}).sort_values("Importance")
    fig_fi = go.Figure(go.Bar(x=fi_df["Importance"], y=fi_df["Feature"], orientation="h",
                               marker=dict(color=fi_df["Importance"],
                                           colorscale=[[0,"#bfdbfe"],[1,"#1d4ed8"]], line=dict(width=0)),
                               text=[f"{v:.3f}" for v in fi_df["Importance"]], textposition="outside"))
    fig_fi.update_layout(height=400, paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                          xaxis=dict(showgrid=True, gridcolor="#f1f5f9", title="Importance Score"),
                          yaxis=dict(showgrid=False), margin=dict(t=10,b=10,l=10,r=60))
    st.plotly_chart(fig_fi, use_container_width=True)
    top3 = fi_df.nlargest(3,"Importance")["Feature"].tolist()
    st.markdown(f'<div class="insight-strip green">🔑 <b>Top 3 predictors:</b> {", ".join(top3)} — these features drive most of the cost variance. Focus health interventions here for maximum premium reduction.</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-card-title">Residual Analysis</div><div class="section-card-sub">Actual vs. Predicted values and error distribution for model diagnostics</div>', unsafe_allow_html=True)
    sel_res = st.selectbox("Select model:", list(fitted_models.keys()), key="res_model")
    _, X_t, y_t, preds = fitted_models[sel_res]
    residuals = np.array(y_t) - preds
    rA, rB = st.columns(2)
    with rA:
        mn = min(preds.min(), np.array(y_t).min())
        mx = max(preds.max(), np.array(y_t).max())
        fig_avp = go.Figure()
        fig_avp.add_trace(go.Scatter(x=preds[:500], y=np.array(y_t)[:500],
                                      mode="markers", marker=dict(color="#2563eb",opacity=0.5,size=5), name="Predictions"))
        fig_avp.add_trace(go.Scatter(x=[mn,mx], y=[mn,mx], mode="lines",
                                      line=dict(color="#ef4444",dash="dot",width=2), name="Perfect Fit"))
        fig_avp.update_layout(title="Actual vs. Predicted", height=320,
                               paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                               xaxis=dict(title="Predicted (₹)", showgrid=True, gridcolor="#f1f5f9"),
                               yaxis=dict(title="Actual (₹)", showgrid=True, gridcolor="#f1f5f9"),
                               legend=dict(orientation="h", x=0.5, xanchor="center", y=1.08),
                               margin=dict(t=40,b=30,l=10,r=10))
        st.plotly_chart(fig_avp, use_container_width=True)
    with rB:
        fig_res = go.Figure(go.Histogram(x=residuals[:2000], nbinsx=50,
                                          marker=dict(color="#06b6d4", opacity=0.8,
                                                      line=dict(color="white", width=0.5))))
        fig_res.add_vline(x=0, line_dash="dot", line_color="#ef4444", annotation_text="Zero Error")
        fig_res.update_layout(title="Residual Distribution", height=320,
                               paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                               xaxis=dict(title="Residual (₹)", showgrid=True, gridcolor="#f1f5f9"),
                               yaxis=dict(title="Count", showgrid=True, gridcolor="#f1f5f9"),
                               margin=dict(t=40,b=30,l=10,r=10))
        st.plotly_chart(fig_res, use_container_width=True)
    mean_res = residuals.mean(); std_res = residuals.std()
    cls = "green" if abs(mean_res) < 500 else "yellow"
    note = "✅ Low bias — predictions are well-centered." if abs(mean_res) < 500 else "⚠️ Some bias detected — model may be systematically over/under-estimating."
    st.markdown(f'<div class="insight-strip {cls}">📊 <b>Residual Stats — {sel_res}:</b> Mean Error = ₹{mean_res:,.0f} | Std Dev = ₹{std_res:,.0f} | {note}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tab4:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-card-title">5-Fold Cross-Validation</div><div class="section-card-sub">Measures how well each model generalizes to unseen data</div>', unsafe_allow_html=True)
    cv_rows = []
    for name, (model, _, _, _) in fitted_models.items():
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            scores = cross_val_score(model, X_train, y_train, cv=5, scoring="r2", n_jobs=-1)
        cv_rows.append({"Model": name, "Mean R²": round(scores.mean(),4),
                        "Std Dev": round(scores.std(),4), "Min": round(scores.min(),4),
                        "Max": round(scores.max(),4), "Folds": scores.tolist()})
    cv_df = pd.DataFrame(cv_rows).sort_values("Mean R²", ascending=False)
    fig_cv = go.Figure()
    for _, row in cv_df.iterrows():
        fig_cv.add_trace(go.Scatter(x=[f"Fold {j+1}" for j in range(5)], y=row["Folds"],
                                     mode="lines+markers", name=row["Model"],
                                     line=dict(width=2.5), marker=dict(size=8, line=dict(color="white", width=1.5))))
    fig_cv.update_layout(height=320, paper_bgcolor=BG, plot_bgcolor=BG, font=dict(family=F, color=FC),
                          yaxis=dict(title="R² Score", showgrid=True, gridcolor="#f1f5f9"),
                          xaxis=dict(showgrid=False),
                          legend=dict(orientation="h", x=0.5, xanchor="center", y=1.1),
                          colorway=COLORS, margin=dict(t=30,b=10,l=10,r=10))
    st.plotly_chart(fig_cv, use_container_width=True)
    st.dataframe(cv_df[["Model","Mean R²","Std Dev","Min","Max"]], use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)

with tab5:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-card-title">Complete Results + Radar Chart</div><div class="section-card-sub">All metrics — click column headers to sort</div>', unsafe_allow_html=True)
    st.dataframe(results, use_container_width=True, hide_index=True)
    fig_radar = go.Figure()
    mx_mae = results["MAE"].max(); mx_rmse = results["RMSE"].max(); mx_mape = results["MAPE %"].max()
    for _, row in results.iterrows():
        vals = [row["R²"], 1-(row["MAE"]/mx_mae), 1-(row["RMSE"]/mx_rmse), 1-(row["MAPE %"]/mx_mape)]
        labels = ["R² Score","MAE (inv)","RMSE (inv)","MAPE (inv)","R² Score"]
        fig_radar.add_trace(go.Scatterpolar(r=vals+[vals[0]], theta=labels, fill="toself", name=row["Model"], opacity=0.75))
    fig_radar.update_layout(height=360, paper_bgcolor=BG, font=dict(family=F, color=FC),
                             polar=dict(radialaxis=dict(visible=True, range=[0,1])),
                             legend=dict(orientation="h", x=0.5, xanchor="center", y=-0.1),
                             colorway=COLORS, margin=dict(t=30,b=30,l=30,r=30))
    st.plotly_chart(fig_radar, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# AI INSIGHTS
st.markdown('<div class="section-heading">🤖 AI Model Recommendations</div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="insight-strip green">🏆 <b>{best['Model']}</b> achieves the highest R² of {best['R²']} with MAE of ₹{best['MAE']:,.0f}. It explains the most variance in insurance charges and is recommended for production use.</div>
<div class="insight-strip">📊 The gap between MAE and RMSE suggests some high-cost outlier patients. Consider outlier post-processing for edge-case accuracy improvements.</div>
<div class="insight-strip yellow">⚙️ For real-time inference, <b>Gradient Boosting</b> offers a good accuracy–speed tradeoff. XGBoost is ideal for batch prediction pipelines.</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
a1, a2, a3 = st.columns(3)
with a1:
    if st.button("🔮 Run New Prediction", use_container_width=True):
        st.switch_page("pages/2_Cost_Prediction.py")
with a2:
    if st.button("📊 View Cost Breakdown", use_container_width=True):
        st.switch_page("pages/1_Cost_Breakdown.py")
with a3:
    if st.button("🏠 Back to Dashboard", use_container_width=True):
        st.switch_page("pages/0_Dashboard.py")

st.markdown('<div class="page-footer">InsureIQ &nbsp;·&nbsp; Smart Insurance Analytics &nbsp;·&nbsp; © 2026</div>', unsafe_allow_html=True)