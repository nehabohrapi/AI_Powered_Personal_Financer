# import streamlit as st
# import pandas as pd
# import numpy as np
# import plotly.graph_objects as go
# import plotly.express as px
# from datetime import datetime, timedelta

# st.set_page_config(page_title="FinSight — Predictions", page_icon="🔮", layout="wide")

# if not st.session_state.get("verified"):
#     st.switch_page("app.py")

# GLOBAL_CSS = """
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
# html, body, .stApp { background: #0a0a0f; font-family: 'DM Sans', sans-serif; color: #e8e4f0; }
# #MainMenu, footer, header { visibility: hidden; }
# .block-container { padding: 0 2rem 2rem !important; max-width: 1200px !important; margin: auto; }
# section[data-testid="stSidebar"] { background: #0d0d18 !important; border-right: 1px solid rgba(124,58,237,0.15) !important; }
# section[data-testid="stSidebar"] * { color: #c4b8e8 !important; }
# section[data-testid="stSidebar"] .stButton > button {
#     background: rgba(124,58,237,0.1) !important; border: 1px solid rgba(124,58,237,0.25) !important;
#     color: #c4b8e8 !important; width: 100% !important; border-radius: 10px !important;
#     margin-bottom: 6px !important; font-size: 14px !important; padding: 10px 16px !important;
# }
# .stButton > button {
#     background: linear-gradient(135deg,#7c3aed,#4f46e5) !important;
#     color: white !important; border: none !important; border-radius: 10px !important;
#     padding: 10px 24px !important; font-weight: 700 !important;
# }
# .page-title {
#     font-family: Syne, sans-serif; font-size: 36px; font-weight: 800;
#     background: linear-gradient(135deg, #e8e4f0, #a855f7);
#     -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 6px;
# }
# .page-sub { color: #888; font-size: 15px; margin-bottom: 32px; }
# .section-title {
#     font-family: Syne, sans-serif; font-size: 20px; font-weight: 700;
#     color: #e8e4f0; margin: 32px 0 16px; border-left: 3px solid #7c3aed; padding-left: 12px;
# }
# .pred-card {
#     background: rgba(255,255,255,0.03); border: 1px solid rgba(124,58,237,0.2);
#     border-radius: 16px; padding: 20px; margin-bottom: 12px;
# }
# .alert-over {
#     background: rgba(239,68,68,0.12); border: 1px solid rgba(239,68,68,0.4);
#     border-radius: 12px; padding: 14px; margin: 6px 0;
# }
# .alert-ok {
#     background: rgba(34,197,94,0.1); border: 1px solid rgba(34,197,94,0.3);
#     border-radius: 12px; padding: 14px; margin: 6px 0;
# }
# .alert-warn {
#     background: rgba(234,179,8,0.1); border: 1px solid rgba(234,179,8,0.4);
#     border-radius: 12px; padding: 14px; margin: 6px 0;
# }
# .capped-badge {
#     display: inline-block; background: rgba(124,58,237,0.2);
#     border: 1px solid rgba(124,58,237,0.5); border-radius: 6px;
#     padding: 2px 8px; font-size: 11px; color: #a855f7; font-weight: 700;
#     margin-left: 8px;
# }
# div[data-testid="stSlider"] * { color: #c4b8e8 !important; }
# </style>
# """
# st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# # ===================== GROWTH RATES =====================
# GROWTH_RATES = {
#     "Food": 0.08, "Shopping": 0.12, "Entertainment": 0.05,
#     "Travel": 0.15, "Bills": 0.03, "Medical": 0.10,
#     "Education": 0.02, "Fuel": 0.07, "Rent": 0.02,
#     "Personal": 0.0, "Uncategorized": 0.0,
# }

# # ===================== SIDEBAR =====================
# user = st.session_state.get("user", {})
# username = user.get("username", "User")

# with st.sidebar:
#     st.markdown(f"""
#     <div style='text-align:center;padding:20px 0 12px;'>
#         <div style='font-family:Syne,sans-serif;font-size:11px;font-weight:700;letter-spacing:1.5px;
#             text-transform:uppercase;color:#7c3aed;margin-bottom:12px;'>💎 AI Powered Finance Advisor</div>
#         <div style='width:52px;height:52px;border-radius:50%;
#         background:linear-gradient(135deg,#7c3aed,#4f46e5);
#         display:flex;align-items:center;justify-content:center;
#         margin:auto;font-size:20px;font-weight:800;color:white;
#         font-family:Syne,sans-serif;'>{username[0].upper()}</div>
#         <div style='margin-top:10px;font-family:Syne,sans-serif;font-weight:700;
#         font-size:16px;color:#e8e4f0;'>{username}</div>
#     </div>
#     <div style='border-top:1px solid rgba(255,255,255,0.06);margin:0 0 16px;'></div>
#     """, unsafe_allow_html=True)
#     if st.button("🏠  Home"):           st.switch_page("pages/1_Home.py")
#     if st.button("📊  Analysis"):       st.switch_page("pages/2_Analysis.py")
#     if st.button("🔮  Predictions"):    st.switch_page("pages/3_Predictions.py")
#     if st.button("🤖  AI Chatbot"):     st.switch_page("pages/4_Chatbot.py")
#     if st.button("🎯  Budget Planner"): st.switch_page("pages/Manual.py")
#     if st.button("📄  Financial Report"): st.switch_page("pages/5_Report.py")
#     for _ in range(5): st.write("")
#     if st.button("🚪  Logout"):
#         for k in list(st.session_state.keys()): del st.session_state[k]
#         st.switch_page("app.py")

# # ===================== PAGE HEADER =====================
# st.markdown("<br>", unsafe_allow_html=True)
# st.markdown("<div class='page-title'>Spending Predictions</div>", unsafe_allow_html=True)
# st.markdown("<div class='page-sub'>AI-powered forecasts — predictions are capped to your budget limits</div>", unsafe_allow_html=True)

# # ===================== LOAD DATA =====================
# df     = st.session_state.get("transactions")
# limits = st.session_state.get("limits", {})

# if df is None or df.empty:
#     st.markdown("""
#     <div style='text-align:center;padding:80px 20px;'>
#         <div style='font-size:64px;margin-bottom:16px;'>🔮</div>
#         <div style='font-family:Syne,sans-serif;font-size:24px;font-weight:700;color:#555;'>No Data to Predict</div>
#         <div style='color:#444;margin-top:8px;'>Upload your bank statement in Analysis first</div>
#     </div>
#     """, unsafe_allow_html=True)
#     if st.button("→ Go to Analysis"):
#         st.switch_page("pages/2_Analysis.py")
#     st.stop()

# debit_df = df[df["Type"] == "Debit"].copy()
# if debit_df.empty:
#     st.warning("No debit transactions found.")
#     st.stop()

# # ===================== BUDGET PLANNER NUDGE =====================
# has_limits = limits and any(v > 0 for v in limits.values())
# if not has_limits:
#     st.markdown("""
#     <div style='background:rgba(124,58,237,0.1);border:1px solid rgba(124,58,237,0.35);
#     border-radius:14px;padding:16px 20px;margin-bottom:24px;'>
#         <span style='color:#a855f7;font-weight:700;'>💡 No budget limits set.</span>
#         <span style='color:#aaa;margin-left:8px;'>
#             Set your limits in the Budget Planner so predictions are automatically capped
#             and you get budget-aware alerts.
#         </span>
#     </div>
#     """, unsafe_allow_html=True)
#     col_btn, _ = st.columns([1, 4])
#     with col_btn:
#         if st.button("🎯 Set Budget Limits"):
#             st.switch_page("pages/Manual.py")

# # ===================== CONTROLS =====================
# forecast_months = st.slider("Forecast horizon (months)", 1, 3)

# # ===================== PREDICTION ENGINE =====================
# cat_summary = (
#     debit_df.groupby("Category")["Amount"]
#     .agg(["sum", "mean", "count"])
#     .reset_index()
# )
# cat_summary.columns = ["Category", "Total", "AvgPerTxn", "Count"]

# np.random.seed(42)
# forecasts = []

# for _, row in cat_summary.iterrows():
#     cat        = row["Category"]
#     base       = row["Total"]
#     rate       = GROWTH_RATES.get(cat, 0.05)
#     noise      = np.random.uniform(-0.02, 0.02)
#     raw_pred   = base * ((1 + rate + noise) ** forecast_months)

#     # ── BUDGET CAP ──────────────────────────────────────────────
#     budget_limit = limits.get(cat, 0) if limits else 0
#     # Scale monthly limit to forecast horizon
#     horizon_limit = budget_limit * forecast_months if budget_limit > 0 else 0

#     was_capped = False
#     if horizon_limit > 0 and raw_pred > horizon_limit:
#         pred       = horizon_limit      # Hard cap: never predict above budget
#         was_capped = True
#     else:
#         pred = raw_pred
#     # ────────────────────────────────────────────────────────────

#     change_pct = ((pred - base) / base) * 100 if base > 0 else 0

#     forecasts.append({
#         "Category":     cat,
#         "Current":      base,
#         "Raw_Pred":     raw_pred,
#         "Predicted":    pred,
#         "Change%":      change_pct,
#         "Budget":       budget_limit,
#         "Horizon_Cap":  horizon_limit,
#         "Was_Capped":   was_capped,
#         "Over_Budget":  raw_pred > horizon_limit and horizon_limit > 0,
#     })

# forecast_df = pd.DataFrame(forecasts).sort_values("Predicted", ascending=False)

# total_current    = forecast_df["Current"].sum()
# total_predicted  = forecast_df["Predicted"].sum()      # already capped
# total_raw        = forecast_df["Raw_Pred"].sum()       # uncapped (for info)
# change           = total_predicted - total_current
# total_budget     = sum(limits.values()) if limits else 0
# horizon_budget   = total_budget * forecast_months if total_budget > 0 else 0

# # ===================== SUMMARY METRICS =====================
# c1, c2, c3, c4 = st.columns(4)
# for col, (lbl, val, clr) in zip([c1, c2, c3, c4], [
#     ("Current Spending",             f"₹{total_current:,.0f}",                               "#a855f7"),
#     (f"Predicted ({forecast_months}mo)", f"₹{total_predicted:,.0f}",                          "#6366f1"),
#     ("Projected Change",             f"{'+'if change>=0 else ''}₹{change:,.0f}",              "#22c55e" if change < 0 else "#ef4444"),
#     ("Budget Cap Applied",           f"₹{horizon_budget:,.0f}" if horizon_budget else "Not set", "#f59e0b"),
# ]):
#     with col:
#         st.markdown(f"""
#         <div style='background:rgba(255,255,255,0.03);border:1px solid rgba(124,58,237,0.2);
#         border-radius:16px;padding:20px 24px;text-align:center;'>
#             <div style='font-family:Syne,sans-serif;font-size:24px;font-weight:800;color:{clr}'>{val}</div>
#             <div style='color:#888;font-size:13px;margin-top:4px;'>{lbl}</div>
#         </div>""", unsafe_allow_html=True)

# # ===================== BUDGET ALERTS =====================
# if has_limits:
#     st.markdown("<div class='section-title'>🚨 Budget Alerts</div>", unsafe_allow_html=True)

#     # Total budget breach (raw uncapped vs horizon budget)
#     if horizon_budget > 0 and total_raw > horizon_budget:
#         excess = total_raw - horizon_budget
#         st.markdown(f"""
#         <div class='alert-over'>
#             🔴 <b>Without budget caps</b> your natural spending trend (₹{total_raw:,.0f})
#             would exceed your {forecast_months}-month budget (₹{horizon_budget:,.0f})
#             by <b>₹{excess:,.0f}</b>. Predictions have been capped at your limits.
#         </div>""", unsafe_allow_html=True)

#     for _, row in forecast_df.iterrows():
#         cat   = row["Category"]
#         limit = row["Budget"]
#         pred  = row["Predicted"]
#         raw   = row["Raw_Pred"]
#         h_cap = row["Horizon_Cap"]
#         capped = row["Was_Capped"]

#         if limit <= 0:
#             continue

#         monthly_pred = pred / forecast_months  # equivalent monthly

#         if capped:
#             # Was over budget — capped, show warning
#             st.markdown(f"""
#             <div class='alert-over'>
#                 🔴 <b>{cat}</b>: Natural trend was ₹{raw:,.0f} but has been
#                 <b>capped at budget limit ₹{h_cap:,.0f}</b>
#                 ({forecast_months}-month limit). Reduce spending to stay within
#                 ₹{limit:,.0f}/month.
#             </div>""", unsafe_allow_html=True)
#         elif pred > limit * forecast_months * 0.85:
#             st.markdown(f"""
#             <div class='alert-warn'>
#                 🟡 <b>{cat}</b>: Predicted ₹{pred:,.0f} is approaching
#                 {forecast_months}-month budget of ₹{h_cap:,.0f}
#                 ({pred/h_cap*100:.0f}% used)
#             </div>""", unsafe_allow_html=True)
#         else:
#             st.markdown(f"""
#             <div class='alert-ok'>
#                 🟢 <b>{cat}</b>: Predicted ₹{pred:,.0f} comfortably within
#                 {forecast_months}-month budget of ₹{h_cap:,.0f}
#                 ({pred/h_cap*100:.0f}% used)
#             </div>""", unsafe_allow_html=True)

# # ===================== FORECAST CHART =====================
# st.markdown("<div class='section-title'>📈 Spending Forecast by Category</div>", unsafe_allow_html=True)

# months_labels = [
#     (datetime.now() + timedelta(days=30 * i)).strftime("%b %Y")
#     for i in range(forecast_months + 1)
# ]

# fig = go.Figure()

# for _, row in forecast_df.head(6).iterrows():
#     cat   = row["Category"]
#     rate  = GROWTH_RATES.get(cat, 0.05)
#     noise = np.random.uniform(-0.01, 0.01)
#     h_cap = row["Horizon_Cap"]

#     # Build trajectory, clamp each month if budget set
#     y_vals = []
#     for i in range(forecast_months + 1):
#         val = row["Current"] * ((1 + rate + noise) ** i)
#         # Monthly cap = budget_limit * i (cumulative) — show as monthly amount
#         month_limit = row["Budget"] * i if row["Budget"] > 0 and i > 0 else None
#         if month_limit and val > month_limit:
#             val = month_limit
#         y_vals.append(val)

#     fig.add_trace(go.Scatter(
#         x=months_labels, y=y_vals, name=cat,
#         mode="lines+markers", line=dict(width=2), marker=dict(size=6)
#     ))

# # Budget reference line
# if horizon_budget > 0:
#     fig.add_hline(
#         y=horizon_budget, line_dash="dash", line_color="#ef4444",
#         annotation_text=f"Total Budget ₹{horizon_budget:,.0f} ({forecast_months}mo)",
#         annotation_position="top right"
#     )

# fig.update_layout(
#     plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
#     font_color="#e8e4f0", height=400,
#     legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#c4b8e8")),
#     margin=dict(l=0, r=0, t=20, b=0),
#     xaxis=dict(gridcolor="rgba(255,255,255,0.05)", color="#888"),
#     yaxis=dict(gridcolor="rgba(255,255,255,0.05)", color="#888", tickprefix="₹"),
# )
# st.plotly_chart(fig, use_container_width=True)

# # ===================== CATEGORY PREDICTION TABLE =====================
# st.markdown("<div class='section-title'>🔮 Category-wise Predictions</div>", unsafe_allow_html=True)

# cols_2 = st.columns(2)
# for idx, (_, row) in enumerate(forecast_df.iterrows()):
#     with cols_2[idx % 2]:
#         clr   = "#ef4444" if row["Change%"] > 10 else ("#22c55e" if row["Change%"] <= 0 else "#f59e0b")
#         arrow = "↑" if row["Change%"] > 0 else "↓"
#         cap_badge = "<span class='capped-badge'>🔒 CAPPED</span>" if row["Was_Capped"] else ""
#         budget_txt = (
#             f"Budget/mo: ₹{row['Budget']:,.0f}" if row["Budget"] > 0 else "No budget set"
#         )
#         st.markdown(f"""
#         <div class='pred-card'>
#             <div style='font-family:Syne,sans-serif;font-size:16px;font-weight:700;color:#e8e4f0;'>
#                 {row['Category']}{cap_badge}
#             </div>
#             <div style='display:flex;gap:24px;margin-top:12px;align-items:center;flex-wrap:wrap;'>
#                 <div>
#                     <div style='color:#888;font-size:12px;'>Current Total</div>
#                     <div style='font-weight:600;color:#c4b8e8;font-size:17px;'>₹{row['Current']:,.0f}</div>
#                 </div>
#                 <div style='color:#333;font-size:20px;'>→</div>
#                 <div>
#                     <div style='color:#888;font-size:12px;'>Predicted ({forecast_months}mo)</div>
#                     <div style='font-family:Syne,sans-serif;color:#a855f7;font-size:20px;font-weight:700;'>
#                         ₹{row['Predicted']:,.0f}
#                     </div>
#                 </div>
#                 <div style='margin-left:auto;text-align:right;'>
#                     <div style='color:#888;font-size:12px;'>Change</div>
#                     <div style='font-weight:700;color:{clr};font-size:18px;'>
#                         {arrow} {abs(row["Change%"]):.1f}%
#                     </div>
#                 </div>
#             </div>
#             <div style='color:#555;font-size:12px;margin-top:10px;border-top:1px solid rgba(255,255,255,0.05);padding-top:8px;'>
#                 {budget_txt}
#                 {"  •  Raw trend: ₹" + f"{row['Raw_Pred']:,.0f}" + " (capped)" if row["Was_Capped"] else ""}
#             </div>
#         </div>""", unsafe_allow_html=True)

# # ===================== SAVINGS TIPS =====================
# st.markdown("<div class='section-title'>💡 Smart Saving Tips</div>", unsafe_allow_html=True)

# # Prioritise capped categories first, then top spenders
# capped_cats = forecast_df[forecast_df["Was_Capped"]]["Category"].tolist()
# top_cats    = forecast_df.head(3)["Category"].tolist()
# priority    = list(dict.fromkeys(capped_cats + top_cats))[:3]  # deduplicated, max 3

# tips = {
#     "Food":          "Order fewer deliveries — cook at home 3×/week to save ₹500–₹1,500/month.",
#     "Shopping":      "Use 'Add to Cart' instead of buying immediately. Wait 48 hrs before purchase.",
#     "Entertainment": "Share subscriptions with family to halve your OTT costs.",
#     "Travel":        "Use monthly passes instead of daily tickets for ₹200–₹800 savings.",
#     "Bills":         "Switch to prepaid plans or bundle services to reduce monthly bills.",
#     "Medical":       "Preventive health checkups annually can avoid large unexpected bills.",
#     "Fuel":          "Plan trips efficiently and maintain tyre pressure to improve mileage.",
#     "Education":     "Look for group discounts and early-bird course pricing.",
#     "Rent":          "Negotiate annually or consider co-living options if feasible.",
#     "Personal":      "Set a weekly discretionary cash limit to keep personal spending in check.",
# }

# for cat in priority:
#     row = forecast_df[forecast_df["Category"] == cat].iloc[0]
#     tip = tips.get(cat, f"Track your {cat} spending closely to identify patterns.")
#     cap_note = (
#         f" <span style='color:#ef4444;font-size:12px;'>"
#         f"⚠ Your trend (₹{row['Raw_Pred']:,.0f}) exceeded budget — prediction capped.</span>"
#         if row["Was_Capped"] else ""
#     )
#     st.markdown(f"""
#     <div class='pred-card'>
#         <b style='color:#a855f7'>🏷️ {cat}</b>{cap_note}<br>
#         <span style='color:#ccc;font-size:14px;'>{tip}</span>
#     </div>""", unsafe_allow_html=True)

# # ===================== BUDGET vs PREDICTED BAR CHART =====================
# if has_limits:
#     st.markdown("<div class='section-title'>📊 Budget vs Predicted (per Category)</div>", unsafe_allow_html=True)

#     bar_df = forecast_df[forecast_df["Budget"] > 0].copy()
#     bar_df["Budget_Horizon"] = bar_df["Budget"] * forecast_months

#     if not bar_df.empty:
#         fig_bar = go.Figure()
#         fig_bar.add_trace(go.Bar(
#             name="Predicted", x=bar_df["Category"], y=bar_df["Predicted"],
#             marker_color="#7c3aed", marker_line_width=0
#         ))
#         fig_bar.add_trace(go.Bar(
#             name=f"Budget ({forecast_months}mo)", x=bar_df["Category"], y=bar_df["Budget_Horizon"],
#             marker_color="rgba(239,68,68,0.35)",
#             marker_line=dict(color="#ef4444", width=1.5)
#         ))
#         fig_bar.update_layout(
#             barmode="group",
#             plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
#             font_color="#e8e4f0", height=300,
#             legend=dict(bgcolor="rgba(0,0,0,0)"),
#             margin=dict(l=0, r=0, t=10, b=0),
#             xaxis=dict(gridcolor="rgba(255,255,255,0.04)", color="#888"),
#             yaxis=dict(gridcolor="rgba(255,255,255,0.04)", color="#888", tickprefix="₹"),
#         )
#         st.plotly_chart(fig_bar, use_container_width=True)















import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="FinSight — Predictions", page_icon="🔮", layout="wide")

if not st.session_state.get("verified"):
    st.switch_page("app.py")

GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
html, body, .stApp { background: #0a0a0f; font-family: 'DM Sans', sans-serif; color: #e8e4f0; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 2rem 2rem !important; max-width: 1200px !important; margin: auto; }
section[data-testid="stSidebar"] { background: #0d0d18 !important; border-right: 1px solid rgba(124,58,237,0.15) !important; }
section[data-testid="stSidebar"] * { color: #c4b8e8 !important; }
section[data-testid="stSidebar"] .stButton > button {
    background: rgba(124,58,237,0.1) !important; border: 1px solid rgba(124,58,237,0.25) !important;
    color: #c4b8e8 !important; width: 100% !important; border-radius: 10px !important;
    margin-bottom: 6px !important; font-size: 14px !important; padding: 10px 16px !important;
}
.stButton > button {
    background: linear-gradient(135deg,#7c3aed,#4f46e5) !important;
    color: white !important; border: none !important; border-radius: 10px !important;
    padding: 10px 24px !important; font-weight: 700 !important;
}
.page-title {
    font-family: Syne, sans-serif; font-size: 36px; font-weight: 800;
    background: linear-gradient(135deg, #e8e4f0, #a855f7);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 6px;
}
.page-sub { color: #888; font-size: 15px; margin-bottom: 32px; }
.section-title {
    font-family: Syne, sans-serif; font-size: 20px; font-weight: 700;
    color: #e8e4f0; margin: 32px 0 16px; border-left: 3px solid #7c3aed; padding-left: 12px;
}
.pred-card {
    background: rgba(255,255,255,0.03); border: 1px solid rgba(124,58,237,0.2);
    border-radius: 16px; padding: 20px; margin-bottom: 12px;
}
.alert-over {
    background: rgba(239,68,68,0.12); border: 1px solid rgba(239,68,68,0.4);
    border-radius: 12px; padding: 14px; margin: 6px 0;
}
.alert-ok {
    background: rgba(34,197,94,0.1); border: 1px solid rgba(34,197,94,0.3);
    border-radius: 12px; padding: 14px; margin: 6px 0;
}
.alert-warn {
    background: rgba(234,179,8,0.1); border: 1px solid rgba(234,179,8,0.4);
    border-radius: 12px; padding: 14px; margin: 6px 0;
}
.capped-badge {
    display: inline-block; background: rgba(124,58,237,0.2);
    border: 1px solid rgba(124,58,237,0.5); border-radius: 6px;
    padding: 2px 8px; font-size: 11px; color: #a855f7; font-weight: 700;
    margin-left: 8px;
}
div[data-testid="stSlider"] * { color: #c4b8e8 !important; }
</style>
"""
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ===================== SIDEBAR =====================
user = st.session_state.get("user", {})
username = user.get("username", "User")

with st.sidebar:
    st.markdown(f"""
    <div style='text-align:center;padding:20px 0 12px;'>
        <div style='font-family:Syne,sans-serif;font-size:11px;font-weight:700;letter-spacing:1.5px;
            text-transform:uppercase;color:#7c3aed;margin-bottom:12px;'>💎 AI Powered Finance Advisor</div>
        <div style='width:52px;height:52px;border-radius:50%;
        background:linear-gradient(135deg,#7c3aed,#4f46e5);
        display:flex;align-items:center;justify-content:center;
        margin:auto;font-size:20px;font-weight:800;color:white;
        font-family:Syne,sans-serif;'>{username[0].upper()}</div>
        <div style='margin-top:10px;font-family:Syne,sans-serif;font-weight:700;
        font-size:16px;color:#e8e4f0;'>{username}</div>
    </div>
    <div style='border-top:1px solid rgba(255,255,255,0.06);margin:0 0 16px;'></div>
    """, unsafe_allow_html=True)
    if st.button("🏠  Home"):           st.switch_page("pages/1_Home.py")
    if st.button("📊  Analysis"):       st.switch_page("pages/2_Analysis.py")
    if st.button("🔮  Predictions"):    st.switch_page("pages/3_Predictions.py")
    if st.button("🤖  AI Chatbot"):     st.switch_page("pages/4_Chatbot.py")
    if st.button("🎯  Budget Planner"): st.switch_page("pages/Manual.py")
    if st.button("📄  Financial Report"): st.switch_page("pages/5_Report.py")
    for _ in range(5): st.write("")
    if st.button("🚪  Logout"):
        for k in list(st.session_state.keys()): del st.session_state[k]
        st.switch_page("app.py")

# ===================== PAGE HEADER =====================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("<div class='page-title'>Spending Predictions</div>", unsafe_allow_html=True)
st.markdown("<div class='page-sub'>AI-powered forecasts — predictions are capped to your budget limits</div>", unsafe_allow_html=True)

# ===================== LOAD DATA =====================
df     = st.session_state.get("transactions")   # from Analysis page (Naive Bayes categorized)
limits = st.session_state.get("limits", {})     # from Manual page (Budget Planner)

if df is None or df.empty:
    st.markdown("""
    <div style='text-align:center;padding:80px 20px;'>
        <div style='font-size:64px;margin-bottom:16px;'>🔮</div>
        <div style='font-family:Syne,sans-serif;font-size:24px;font-weight:700;color:#555;'>No Data to Predict</div>
        <div style='color:#444;margin-top:8px;'>Upload your bank statement in Analysis first</div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("→ Go to Analysis"):
        st.switch_page("pages/2_Analysis.py")
    st.stop()

debit_df = df[df["Type"] == "Debit"].copy()
if debit_df.empty:
    st.warning("No debit transactions found.")
    st.stop()

# ===================== BUDGET PLANNER NUDGE =====================
has_limits = limits and any(v > 0 for v in limits.values())
if not has_limits:
    st.markdown("""
    <div style='background:rgba(124,58,237,0.1);border:1px solid rgba(124,58,237,0.35);
    border-radius:14px;padding:16px 20px;margin-bottom:24px;'>
        <span style='color:#a855f7;font-weight:700;'>💡 No budget limits set.</span>
        <span style='color:#aaa;margin-left:8px;'>
            Set your limits in the Budget Planner so predictions are automatically capped
            and you get budget-aware alerts.
        </span>
    </div>
    """, unsafe_allow_html=True)
    col_btn, _ = st.columns([1, 4])
    with col_btn:
        if st.button("🎯 Set Budget Limits"):
            st.switch_page("pages/Manual.py")

# ===================== CONTROLS =====================
forecast_months = st.slider("Forecast horizon (months)", 1, 3)

# ===================== DATE PARSING =====================
# Analysis page stores Date as string e.g. "15 Jan, 2024" or "15 Jan 2024"
def parse_date_safe(d):
    if pd.isnull(d) or str(d).strip() == "":
        return pd.NaT
    s = str(d).strip()
    for fmt in ["%d %b, %Y", "%d %b %Y", "%d %B, %Y", "%d %B %Y"]:
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return pd.NaT

debit_df["ParsedDate"] = debit_df["Date"].apply(parse_date_safe)
all_dates_null         = debit_df["ParsedDate"].isna().all()

if not all_dates_null:
    debit_df["YearMonth"] = debit_df["ParsedDate"].dt.to_period("M")
    n_months_in_data      = debit_df["YearMonth"].nunique()
else:
    debit_df["YearMonth"] = "2024-01"
    n_months_in_data      = 1

# ===================== SEASONAL FACTORS (Indian calendar) =====================
SEASONAL_FACTORS = {
    1: 0.95, 2: 0.90, 3: 1.00, 4: 0.95, 5: 0.98,
    6: 1.05, 7: 1.02, 8: 1.00, 9: 1.10,
    10: 1.20, 11: 1.05, 12: 1.15,
}

# ===================== ML PREDICTION ENGINE =====================
# Replaces the old GROWTH_RATES formula with real Linear Regression
# Uses monthly totals per category from Analysis page transactions
# Falls back gracefully if < 3 months of data

def ml_predict_category(cat_df, forecast_months):
    """
    Linear Regression on monthly spending totals.
    Predicts `forecast_months` steps ahead from last known month.
    Returns raw_pred (pre-budget-cap) and method label.
    """
    if not all_dates_null:
        monthly = (
            cat_df.groupby("YearMonth")["Amount"]
            .sum()
            .reset_index()
            .sort_values("YearMonth")
        )
        values = monthly["Amount"].values
        n      = len(values)
    else:
        # No dates parsed — use total as single data point
        values = np.array([cat_df["Amount"].sum()])
        n      = 1

    # ── 3+ months: full Linear Regression ──────────────────────
    if n >= 3:
        X     = np.arange(n).reshape(-1, 1)
        model = LinearRegression()
        model.fit(X, values)
        # Predict `forecast_months` steps ahead from last known point
        raw_pred = float(model.predict([[n - 1 + forecast_months]])[0])
        method   = "Linear Regression"

    # ── 2 months: extend the slope manually ────────────────────
    elif n == 2:
        slope    = float(values[1] - values[0])
        raw_pred = float(values[-1]) + slope * forecast_months
        method   = "Trend extrapolation"

    # ── 1 month / no dates: use total directly ─────────────────
    else:
        raw_pred = float(values[0])
        method   = "Historical average"

    # Apply seasonal adjustment for the target month
    target_month    = (datetime.now() + timedelta(days=30 * forecast_months)).month
    seasonal_factor = SEASONAL_FACTORS.get(target_month, 1.0)
    raw_pred        = max(0.0, raw_pred * seasonal_factor)

    return raw_pred, method


# ── Group by category (same as before) ─────────────────────────
cat_summary = (
    debit_df.groupby("Category")["Amount"]
    .agg(["sum", "mean", "count"])
    .reset_index()
)
cat_summary.columns = ["Category", "Total", "AvgPerTxn", "Count"]

forecasts = []

for _, row in cat_summary.iterrows():
    cat          = row["Category"]
    base         = row["Total"]   # total historical spend for this category
    cat_df       = debit_df[debit_df["Category"] == cat]

    # ── ML prediction ──────────────────────────────────────────
    raw_pred, method = ml_predict_category(cat_df, forecast_months)

    # ── Budget cap (from Manual/Budget Planner page) ────────────
    budget_limit  = limits.get(cat, 0) if limits else 0
    horizon_limit = budget_limit * forecast_months if budget_limit > 0 else 0

    was_capped = False
    if horizon_limit > 0 and raw_pred > horizon_limit:
        pred       = horizon_limit
        was_capped = True
    else:
        pred = raw_pred

    change_pct = ((pred - base) / base) * 100 if base > 0 else 0

    forecasts.append({
        "Category":    cat,
        "Current":     base,
        "Raw_Pred":    raw_pred,
        "Predicted":   pred,
        "Change%":     change_pct,
        "Budget":      budget_limit,
        "Horizon_Cap": horizon_limit,
        "Was_Capped":  was_capped,
        "Over_Budget": raw_pred > horizon_limit and horizon_limit > 0,
        "Method":      method,
    })

forecast_df = pd.DataFrame(forecasts).sort_values("Predicted", ascending=False)

total_current   = forecast_df["Current"].sum()
total_predicted = forecast_df["Predicted"].sum()
total_raw       = forecast_df["Raw_Pred"].sum()
change          = total_predicted - total_current
total_budget    = sum(limits.values()) if limits else 0
horizon_budget  = total_budget * forecast_months if total_budget > 0 else 0

# ===================== SUMMARY METRICS =====================
c1, c2, c3, c4 = st.columns(4)
for col, (lbl, val, clr) in zip([c1, c2, c3, c4], [
    ("Current Spending",             f"₹{total_current:,.0f}",                               "#a855f7"),
    (f"Predicted ({forecast_months}mo)", f"₹{total_predicted:,.0f}",                          "#6366f1"),
    ("Projected Change",             f"{'+'if change>=0 else ''}₹{change:,.0f}",              "#22c55e" if change < 0 else "#ef4444"),
    ("Budget Cap Applied",           f"₹{horizon_budget:,.0f}" if horizon_budget else "Not set", "#f59e0b"),
]):
    with col:
        st.markdown(f"""
        <div style='background:rgba(255,255,255,0.03);border:1px solid rgba(124,58,237,0.2);
        border-radius:16px;padding:20px 24px;text-align:center;'>
            <div style='font-family:Syne,sans-serif;font-size:24px;font-weight:800;color:{clr}'>{val}</div>
            <div style='color:#888;font-size:13px;margin-top:4px;'>{lbl}</div>
        </div>""", unsafe_allow_html=True)

# ===================== BUDGET ALERTS =====================
if has_limits:
    st.markdown("<div class='section-title'>🚨 Budget Alerts</div>", unsafe_allow_html=True)

    if horizon_budget > 0 and total_raw > horizon_budget:
        excess = total_raw - horizon_budget
        st.markdown(f"""
        <div class='alert-over'>
            🔴 <b>Without budget caps</b> your ML-predicted spending (₹{total_raw:,.0f})
            would exceed your {forecast_months}-month budget (₹{horizon_budget:,.0f})
            by <b>₹{excess:,.0f}</b>. Predictions have been capped at your limits.
        </div>""", unsafe_allow_html=True)

    for _, row in forecast_df.iterrows():
        cat    = row["Category"]
        limit  = row["Budget"]
        pred   = row["Predicted"]
        raw    = row["Raw_Pred"]
        h_cap  = row["Horizon_Cap"]
        capped = row["Was_Capped"]

        if limit <= 0:
            continue

        if capped:
            st.markdown(f"""
            <div class='alert-over'>
                🔴 <b>{cat}</b>: ML trend predicted ₹{raw:,.0f} but has been
                <b>capped at budget limit ₹{h_cap:,.0f}</b>
                ({forecast_months}-month limit). Reduce spending to stay within
                ₹{limit:,.0f}/month.
            </div>""", unsafe_allow_html=True)
        elif pred > limit * forecast_months * 0.85:
            st.markdown(f"""
            <div class='alert-warn'>
                🟡 <b>{cat}</b>: Predicted ₹{pred:,.0f} is approaching
                {forecast_months}-month budget of ₹{h_cap:,.0f}
                ({pred/h_cap*100:.0f}% used)
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class='alert-ok'>
                🟢 <b>{cat}</b>: Predicted ₹{pred:,.0f} comfortably within
                {forecast_months}-month budget of ₹{h_cap:,.0f}
                ({pred/h_cap*100:.0f}% used)
            </div>""", unsafe_allow_html=True)

# ===================== FORECAST CHART =====================
st.markdown("<div class='section-title'>📈 Spending Forecast by Category</div>", unsafe_allow_html=True)

months_labels = [
    (datetime.now() + timedelta(days=30 * i)).strftime("%b %Y")
    for i in range(forecast_months + 1)
]

fig = go.Figure()

for _, row in forecast_df.head(6).iterrows():
    cat      = row["Category"]
    cat_df   = debit_df[debit_df["Category"] == cat]
    h_cap    = row["Horizon_Cap"]

    # Build ML trajectory month-by-month for the chart
    y_vals = []
    for i in range(forecast_months + 1):
        if i == 0:
            y_vals.append(row["Current"])
        else:
            month_pred, _ = ml_predict_category(cat_df, i)
            # Apply cumulative budget cap for this horizon
            month_cap = row["Budget"] * i if row["Budget"] > 0 else None
            if month_cap and month_pred > month_cap:
                month_pred = month_cap
            y_vals.append(month_pred)

    fig.add_trace(go.Scatter(
        x=months_labels, y=y_vals, name=cat,
        mode="lines+markers", line=dict(width=2), marker=dict(size=6)
    ))

if horizon_budget > 0:
    fig.add_hline(
        y=horizon_budget, line_dash="dash", line_color="#ef4444",
        annotation_text=f"Total Budget ₹{horizon_budget:,.0f} ({forecast_months}mo)",
        annotation_position="top right"
    )

fig.update_layout(
    plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
    font_color="#e8e4f0", height=400,
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#c4b8e8")),
    margin=dict(l=0, r=0, t=20, b=0),
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", color="#888"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", color="#888", tickprefix="₹"),
)
st.plotly_chart(fig, use_container_width=True)

# ===================== CATEGORY PREDICTION TABLE =====================
st.markdown("<div class='section-title'>🔮 Category-wise Predictions</div>", unsafe_allow_html=True)

cols_2 = st.columns(2)
for idx, (_, row) in enumerate(forecast_df.iterrows()):
    with cols_2[idx % 2]:
        clr       = "#ef4444" if row["Change%"] > 10 else ("#22c55e" if row["Change%"] <= 0 else "#f59e0b")
        arrow     = "↑" if row["Change%"] > 0 else "↓"
        cap_badge = "<span class='capped-badge'>🔒 CAPPED</span>" if row["Was_Capped"] else ""
        budget_txt = (
            f"Budget/mo: ₹{row['Budget']:,.0f}" if row["Budget"] > 0 else "No budget set"
        )
        st.markdown(f"""
        <div class='pred-card'>
            <div style='font-family:Syne,sans-serif;font-size:16px;font-weight:700;color:#e8e4f0;'>
                {row['Category']}{cap_badge}
            </div>
            <div style='color:#555;font-size:11px;margin-top:3px;'>🧠 {row['Method']}</div>
            <div style='display:flex;gap:24px;margin-top:12px;align-items:center;flex-wrap:wrap;'>
                <div>
                    <div style='color:#888;font-size:12px;'>Current Total</div>
                    <div style='font-weight:600;color:#c4b8e8;font-size:17px;'>₹{row['Current']:,.0f}</div>
                </div>
                <div style='color:#333;font-size:20px;'>→</div>
                <div>
                    <div style='color:#888;font-size:12px;'>Predicted ({forecast_months}mo)</div>
                    <div style='font-family:Syne,sans-serif;color:#a855f7;font-size:20px;font-weight:700;'>
                        ₹{row['Predicted']:,.0f}
                    </div>
                </div>
                <div style='margin-left:auto;text-align:right;'>
                    <div style='color:#888;font-size:12px;'>Change</div>
                    <div style='font-weight:700;color:{clr};font-size:18px;'>
                        {arrow} {abs(row["Change%"]):.1f}%
                    </div>
                </div>
            </div>
            <div style='color:#555;font-size:12px;margin-top:10px;border-top:1px solid rgba(255,255,255,0.05);padding-top:8px;'>
                {budget_txt}
                {"  •  Raw ML trend: ₹" + f"{row['Raw_Pred']:,.0f}" + " (capped)" if row["Was_Capped"] else ""}
            </div>
        </div>""", unsafe_allow_html=True)

# ===================== SAVINGS TIPS =====================
st.markdown("<div class='section-title'>💡 Smart Saving Tips</div>", unsafe_allow_html=True)

capped_cats = forecast_df[forecast_df["Was_Capped"]]["Category"].tolist()
top_cats    = forecast_df.head(3)["Category"].tolist()
priority    = list(dict.fromkeys(capped_cats + top_cats))[:3]

tips = {
    "Food":          "Order fewer deliveries — cook at home 3×/week to save ₹500–₹1,500/month.",
    "Shopping":      "Use 'Add to Cart' instead of buying immediately. Wait 48 hrs before purchase.",
    "Entertainment": "Share subscriptions with family to halve your OTT costs.",
    "Travel":        "Use monthly passes instead of daily tickets for ₹200–₹800 savings.",
    "Bills":         "Switch to prepaid plans or bundle services to reduce monthly bills.",
    "Medical":       "Preventive health checkups annually can avoid large unexpected bills.",
    "Fuel":          "Plan trips efficiently and maintain tyre pressure to improve mileage.",
    "Education":     "Look for group discounts and early-bird course pricing.",
    "Rent":          "Negotiate annually or consider co-living options if feasible.",
    "Personal":      "Set a weekly discretionary cash limit to keep personal spending in check.",
}

for cat in priority:
    row = forecast_df[forecast_df["Category"] == cat].iloc[0]
    tip = tips.get(cat, f"Track your {cat} spending closely to identify patterns.")
    cap_note = (
        f" <span style='color:#ef4444;font-size:12px;'>"
        f"⚠ ML trend (₹{row['Raw_Pred']:,.0f}) exceeded budget — prediction capped.</span>"
        if row["Was_Capped"] else ""
    )
    st.markdown(f"""
    <div class='pred-card'>
        <b style='color:#a855f7'>🏷️ {cat}</b>{cap_note}<br>
        <span style='color:#ccc;font-size:14px;'>{tip}</span>
    </div>""", unsafe_allow_html=True)

# ===================== BUDGET vs PREDICTED BAR CHART =====================
if has_limits:
    st.markdown("<div class='section-title'>📊 Budget vs Predicted (per Category)</div>", unsafe_allow_html=True)

    bar_df = forecast_df[forecast_df["Budget"] > 0].copy()
    bar_df["Budget_Horizon"] = bar_df["Budget"] * forecast_months

    if not bar_df.empty:
        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(
            name="ML Predicted", x=bar_df["Category"], y=bar_df["Predicted"],
            marker_color="#7c3aed", marker_line_width=0
        ))
        fig_bar.add_trace(go.Bar(
            name=f"Budget ({forecast_months}mo)", x=bar_df["Category"], y=bar_df["Budget_Horizon"],
            marker_color="rgba(239,68,68,0.35)",
            marker_line=dict(color="#ef4444", width=1.5)
        ))
        fig_bar.update_layout(
            barmode="group",
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            font_color="#e8e4f0", height=300,
            legend=dict(bgcolor="rgba(0,0,0,0)"),
            margin=dict(l=0, r=0, t=10, b=0),
            xaxis=dict(gridcolor="rgba(255,255,255,0.04)", color="#888"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.04)", color="#888", tickprefix="₹"),
        )
        st.plotly_chart(fig_bar, use_container_width=True)