import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import io
import base64

st.set_page_config(page_title="AI Powered Finance Advisor — Financial Report", page_icon="📄", layout="wide")

if not st.session_state.get("verified"):
    st.switch_page("app.py")

user     = st.session_state.get("user", {})
username = user.get("username", "User")

# ─────────────────────── STYLES ───────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
*{box-sizing:border-box}
html,body,.stApp{background:#0a0a0f;font-family:'DM Sans',sans-serif;color:#e8e4f0}
#MainMenu,footer,header{visibility:hidden}
.block-container{padding:0 2rem 3rem!important;max-width:1200px!important;margin:auto}
::-webkit-scrollbar{width:4px}::-webkit-scrollbar-thumb{background:#7c3aed;border-radius:2px}

section[data-testid="stSidebar"]{background:#0d0d18!important;border-right:1px solid rgba(124,58,237,0.15)!important}
section[data-testid="stSidebar"] *{color:#c4b8e8!important}
section[data-testid="stSidebar"] .stButton>button{
    background:rgba(124,58,237,0.08)!important;border:1px solid rgba(124,58,237,0.2)!important;
    color:#c4b8e8!important;width:100%!important;text-align:left!important;border-radius:10px!important;
    margin-bottom:5px!important;font-size:14px!important;padding:10px 16px!important}
section[data-testid="stSidebar"] .stButton>button:hover{background:rgba(124,58,237,0.28)!important;color:white!important}

.stButton>button{
    background:linear-gradient(135deg,#7c3aed,#4f46e5)!important;color:white!important;
    border:none!important;border-radius:12px!important;padding:12px 20px!important;
    font-family:'Syne',sans-serif!important;font-weight:700!important;font-size:14px!important;
    transition:all 0.25s!important}
.stButton>button:hover{transform:translateY(-2px)!important;box-shadow:0 8px 24px rgba(124,58,237,0.45)!important}

.report-card{background:rgba(255,255,255,0.03);border:1px solid rgba(124,58,237,0.2);
    border-radius:16px;padding:24px 28px;margin-bottom:16px}
.section-hdr{font-family:Syne,sans-serif;font-size:18px;font-weight:700;color:#e8e4f0;
    border-left:3px solid #7c3aed;padding-left:12px;margin:28px 0 14px}
.kpi-box{background:rgba(255,255,255,0.03);border:1px solid rgba(124,58,237,0.2);
    border-radius:14px;padding:20px;text-align:center}
.kpi-val{font-family:Syne,sans-serif;font-size:24px;font-weight:800;color:#a855f7}
.kpi-lbl{color:#888;font-size:12px;margin-top:4px}

.rec-card{border-radius:14px;padding:18px 22px;margin-bottom:12px}
.rec-card.green{background:rgba(34,197,94,0.08);border:1px solid rgba(34,197,94,0.3)}
.rec-card.yellow{background:rgba(234,179,8,0.08);border:1px solid rgba(234,179,8,0.3)}
.rec-card.red{background:rgba(239,68,68,0.08);border:1px solid rgba(239,68,68,0.3)}
.rec-card.blue{background:rgba(59,130,246,0.08);border:1px solid rgba(59,130,246,0.3)}
.rec-card.purple{background:rgba(124,58,237,0.1);border:1px solid rgba(124,58,237,0.3)}

.download-btn{
    display:inline-block;
    background:linear-gradient(135deg,#7c3aed,#4f46e5);
    color:white!important;text-decoration:none;
    padding:14px 32px;border-radius:12px;
    font-family:Syne,sans-serif;font-weight:700;font-size:15px;
    transition:all 0.3s;margin-top:8px}
.download-btn:hover{box-shadow:0 8px 28px rgba(124,58,237,0.5);transform:translateY(-2px)}
</style>
""", unsafe_allow_html=True)

# ─────────────────────── SIDEBAR ───────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style='text-align:center;padding:20px 0 14px;'>
        <div style='font-family:Syne,sans-serif;font-size:10px;font-weight:700;
            letter-spacing:2px;text-transform:uppercase;color:#7c3aed;margin-bottom:12px;'>
            💎 AI Powered Finance Advisor
        </div>
        <div style='width:54px;height:54px;border-radius:50%;
            background:linear-gradient(135deg,#7c3aed,#4f46e5);
            display:flex;align-items:center;justify-content:center;
            margin:auto;font-size:22px;font-weight:800;color:white;font-family:Syne,sans-serif;'>
            {username[0].upper()}
        </div>
        <div style='margin-top:10px;font-family:Syne,sans-serif;font-weight:700;
            font-size:16px;color:#e8e4f0;'>{username}</div>
    </div>
    <div style='border-top:1px solid rgba(255,255,255,0.06);margin:0 0 14px;'></div>
    """, unsafe_allow_html=True)
    if st.button("🏠  Home",             use_container_width=True): st.switch_page("pages/1_Home.py")
    if st.button("📊  Analysis",         use_container_width=True): st.switch_page("pages/2_Analysis.py")
    if st.button("🔮  Predictions",      use_container_width=True): st.switch_page("pages/3_Predictions.py")
    if st.button("🤖  AI Chatbot",       use_container_width=True): st.switch_page("pages/4_Chatbot.py")
    if st.button("🎯  Budget Planner",   use_container_width=True): st.switch_page("pages/Manual.py")
    if st.button("📄  Financial Report", use_container_width=True): st.switch_page("pages/5_Report.py")
    for _ in range(5): st.write("")
    if st.button("🚪  Logout", use_container_width=True):
        for k in list(st.session_state.keys()): del st.session_state[k]
        st.switch_page("app.py")

# ─────────────────────── PAGE HEADER ───────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style='font-family:Syne,sans-serif;font-size:38px;font-weight:800;
    background:linear-gradient(135deg,#e8e4f0,#a855f7);-webkit-background-clip:text;
    -webkit-text-fill-color:transparent;margin-bottom:6px;'>
    📄 Financial Report
</div>
<div style='color:#888;font-size:15px;margin-bottom:28px;'>
    AI-powered financial analysis · personalised investment &amp; savings recommendations · downloadable PDF
</div>
""", unsafe_allow_html=True)

# ─────────────────────── NO DATA GUARD ───────────────────────
df = st.session_state.get("transactions")
limits = st.session_state.get("limits", {})
user_data = st.session_state.get("user", {})

if df is None or df.empty:
    st.markdown("""
    <div style='background:rgba(124,58,237,0.1);border:1px solid rgba(124,58,237,0.3);
        border-radius:16px;padding:32px;text-align:center;'>
        <div style='font-size:48px;margin-bottom:14px;'>📂</div>
        <div style='font-family:Syne,sans-serif;font-size:20px;font-weight:700;color:#e8e4f0;margin-bottom:8px;'>
            No Transaction Data Found
        </div>
        <div style='color:#888;font-size:14px;'>
            Please upload your bank statement in the Analysis page first, then come back here to generate your report.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("📊 Go to Analysis to Upload Data"):
        st.switch_page("pages/2_Analysis.py")
    st.stop()

# ─────────────────────── COMPUTE METRICS ───────────────────────
df = df.copy()
df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)

has_type = "Type" in df.columns
total_credit = df[df["Type"]=="Credit"]["Amount"].sum() if has_type else 0
total_debit  = df[df["Type"]=="Debit" ]["Amount"].sum() if has_type else df["Amount"].sum()
balance      = total_credit - total_debit
txn_count    = len(df)

income = user_data.get("monthly_income", 0) or total_credit or 0
savings_rate = ((income - total_debit) / income * 100) if income > 0 else 0
savings_rate = max(0, min(100, savings_rate))

# Category breakdown
cat_spend = {}
if "Category" in df.columns:
    cat_spend = df.groupby("Category")["Amount"].sum().sort_values(ascending=False).to_dict()

top_cat    = max(cat_spend, key=cat_spend.get) if cat_spend else "N/A"
top_amount = cat_spend.get(top_cat, 0)

# Budget adherence
budget_limit = user_data.get("monthly_income", 0) * (user_data.get("budget_percent", 70) / 100)
over_budget  = total_debit > budget_limit if budget_limit > 0 else None

now = datetime.now()

# ─────────────────────── KPI ROW ───────────────────────
st.markdown('<div class="section-hdr">📊 Key Financial Metrics</div>', unsafe_allow_html=True)
k1,k2,k3,k4,k5 = st.columns(5)
kpis = [
    (k1,"💹",f"₹{total_credit:,.0f}","Total Income"),
    (k2,"💸",f"₹{total_debit:,.0f}","Total Spent"),
    (k3,"🏦",f"₹{abs(balance):,.0f}",f"{'Surplus' if balance>=0 else 'Deficit'}"),
    (k4,"📋",str(txn_count),"Transactions"),
    (k5,"💰",f"{savings_rate:.1f}%","Savings Rate"),
]
for col,icon,val,lbl in kpis:
    with col:
        st.markdown(f"""<div class='kpi-box'>
            <div style='font-size:22px;margin-bottom:6px;'>{icon}</div>
            <div class='kpi-val'>{val}</div>
            <div class='kpi-lbl'>{lbl}</div>
        </div>""", unsafe_allow_html=True)

# ─────────────────────── CHARTS ───────────────────────
st.markdown("<br>", unsafe_allow_html=True)

if cat_spend:
    st.markdown('<div class="section-hdr">📈 Spending Breakdown</div>', unsafe_allow_html=True)
    ch1, ch2 = st.columns(2)

    with ch1:
        fig_pie = px.pie(
            names=list(cat_spend.keys()),
            values=list(cat_spend.values()),
            hole=0.45,
            color_discrete_sequence=px.colors.sequential.Purpor[::-1],
            title="Spending by Category"
        )
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
            font_color="#e8e4f0",title_font_family="Syne",title_font_size=16,
            legend=dict(font=dict(color="#c4b8e8",size=11)),margin=dict(t=40,b=20)
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with ch2:
        fig_bar = px.bar(
            x=list(cat_spend.keys()),
            y=list(cat_spend.values()),
            color=list(cat_spend.values()),
            color_continuous_scale="Purpor",
            labels={"x":"Category","y":"Amount (₹)"},
            title="Category-wise Spend (₹)"
        )
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
            font_color="#e8e4f0",title_font_family="Syne",title_font_size=16,
            coloraxis_showscale=False,xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.05)"),margin=dict(t=40,b=20)
        )
        st.plotly_chart(fig_bar, use_container_width=True)

# Budget vs Actual
if limits:
    st.markdown('<div class="section-hdr">🎯 Budget vs Actual Spend</div>', unsafe_allow_html=True)
    categories = [c for c in limits if limits[c] > 0]
    if categories:
        actual_vals = [cat_spend.get(c, 0) for c in categories]
        limit_vals  = [limits[c] for c in categories]
        fig_bva = go.Figure()
        fig_bva.add_trace(go.Bar(name="Budget Limit", x=categories, y=limit_vals,
            marker_color="rgba(124,58,237,0.4)", marker_line_color="#7c3aed", marker_line_width=1))
        fig_bva.add_trace(go.Bar(name="Actual Spend", x=categories, y=actual_vals,
            marker_color="rgba(239,68,68,0.7)"))
        fig_bva.update_layout(
            barmode="group",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
            font_color="#e8e4f0",legend=dict(font=dict(color="#c4b8e8")),
            xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
            yaxis=dict(gridcolor="rgba(255,255,255,0.05)"),margin=dict(t=20,b=20)
        )
        st.plotly_chart(fig_bva, use_container_width=True)

# ─────────────────────── AI RECOMMENDATIONS ───────────────────────
st.markdown('<div class="section-hdr">🤖 AI-Powered Recommendations</div>', unsafe_allow_html=True)

recs = []

# 1. Savings rate
if savings_rate >= 20:
    recs.append(("green","✅","Excellent Savings Rate",
        f"Your savings rate of {savings_rate:.1f}% is strong. Maintain this discipline and consider routing surplus funds into diversified mutual funds or index funds.",
        "Continue current habits"))
elif savings_rate >= 10:
    recs.append(("yellow","⚠️","Moderate Savings Rate",
        f"Your savings rate is {savings_rate:.1f}%. Try increasing it to 20%+ by trimming discretionary spending. Even a 5% improvement could add ₹{(income*0.05):,.0f}/month to savings.",
        "Actionable: Cut 1-2 non-essential subscriptions"))
else:
    recs.append(("red","🚨","Low Savings Rate",
        f"Your savings rate of {savings_rate:.1f}% is below the recommended 20%. Review your {top_cat} spending (₹{top_amount:,.0f}) as your top expense category.",
        "Priority: Reduce top expense category"))

# 2. Top spending category
if top_cat != "N/A" and top_amount > 0:
    pct = (top_amount / total_debit * 100) if total_debit > 0 else 0
    if pct > 40:
        recs.append(("yellow","💡","High Concentration in One Category",
            f"{top_cat} accounts for {pct:.1f}% of your spending (₹{top_amount:,.0f}). Consider capping it at 30-35% of your total budget for better balance.",
            f"Set a hard limit of ₹{int(total_debit*0.35):,} for {top_cat}"))
    else:
        recs.append(("green","✅","Balanced Spending Distribution",
            f"Your spending is reasonably distributed. {top_cat} is your top category at {pct:.1f}% of total spend — within healthy range.",
            "Maintain this balance"))

# 3. Investment suggestions
monthly_surplus = max(0, income - total_debit)
if monthly_surplus > 0:
    sip_amt   = int(monthly_surplus * 0.5)
    emerg_amt = int(monthly_surplus * 0.3)
    ppf_amt   = int(monthly_surplus * 0.2)
    recs.append(("blue","📈","Investment Recommendations",
        f"With a monthly surplus of ₹{monthly_surplus:,.0f}, consider this allocation:\n"
        f"• SIP in Index Funds: ₹{sip_amt:,}/month (50% of surplus) — long-term wealth creation\n"
        f"• Emergency Fund: ₹{emerg_amt:,}/month (30%) — build 6-month expense buffer\n"
        f"• PPF/ELSS for Tax Saving: ₹{ppf_amt:,}/month (20%) — Section 80C benefits",
        "Start a SIP today — even small amounts compound significantly"))
else:
    recs.append(("red","🚨","No Investable Surplus",
        "Your expenses currently exceed or match your income. Focus first on creating a monthly surplus by reducing non-essential spending before investing.",
        "Goal: Create ₹2,000+ monthly surplus within 60 days"))

# 4. Budget overage warnings
if limits:
    over_cats = [c for c in limits if limits[c] > 0 and cat_spend.get(c, 0) > limits[c]]
    if over_cats:
        over_detail = ", ".join([f"{c} (+₹{cat_spend[c]-limits[c]:,.0f})" for c in over_cats])
        recs.append(("red","🚨","Budget Limits Exceeded",
            f"You have exceeded your budget in: {over_detail}. Overspending in these categories is the primary drain on your savings.",
            "Review these categories immediately and set spending alerts"))
    else:
        recs.append(("green","✅","Within Budget",
            "Great discipline! You are within your set budget limits for all tracked categories. Keep it up!",
            "Consider increasing savings target to 25%"))

# 5. Future savings projection
if monthly_surplus > 0:
    proj_1y  = monthly_surplus * 12
    proj_5y  = monthly_surplus * 12 * 5 * 1.12  # 12% annual return estimate
    proj_10y = monthly_surplus * 12 * 10 * 1.12
    recs.append(("purple","🔮","Savings & Growth Projection",
        f"If you consistently save ₹{monthly_surplus:,.0f}/month:\n"
        f"• In 1 year: ₹{proj_1y:,.0f} saved\n"
        f"• In 5 years (with 12% returns): ₹{proj_5y:,.0f} estimated\n"
        f"• In 10 years (with 12% returns): ₹{proj_10y:,.0f} estimated\n"
        "* Projections assume consistent savings and 12% p.a. compounded return (historical Nifty 50 avg).",
        "Time in the market beats timing the market"))

# Render recommendations
color_map = {"green":"#22c55e","yellow":"#eab308","red":"#ef4444","blue":"#3b82f6","purple":"#a855f7"}
for color, icon, title, body, action in recs:
    st.markdown(f"""
    <div class='rec-card {color}'>
        <div style='font-family:Syne,sans-serif;font-size:16px;font-weight:700;
            color:{color_map[color]};margin-bottom:8px;'>{icon} {title}</div>
        <div style='color:#c4b8e8;font-size:14px;line-height:1.7;white-space:pre-line;margin-bottom:8px;'>{body}</div>
        <div style='background:rgba(255,255,255,0.05);border-radius:8px;padding:8px 14px;
            font-size:12px;color:#a0a0c0;font-weight:600;'>💡 Action: {action}</div>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────── PDF GENERATION ───────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="section-hdr">⬇️ Download Financial Report</div>', unsafe_allow_html=True)

def generate_pdf():
    try:
        from fpdf import FPDF
    except ImportError:
        return None

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # ── Cover ──
    pdf.set_fill_color(10, 10, 15)
    pdf.rect(0, 0, 210, 297, "F")

    pdf.set_font("Helvetica", "B", 26)
    pdf.set_text_color(168, 85, 247)
    pdf.ln(20)
    pdf.cell(0, 12, "AI Powered Finance Advisor", ln=True, align="C")
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(232, 228, 240)
    pdf.cell(0, 10, "Personal Financial Report", ln=True, align="C")
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(136, 136, 136)
    pdf.cell(0, 8, f"Prepared for: {username}  |  Date: {now.strftime('%d %B %Y')}", ln=True, align="C")
    pdf.ln(10)

    # Divider
    pdf.set_draw_color(124, 58, 237)
    pdf.set_line_width(0.8)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(8)

    def section_header(title):
        pdf.set_font("Helvetica", "B", 13)
        pdf.set_text_color(168, 85, 247)
        pdf.ln(4)
        pdf.cell(0, 8, title, ln=True)
        pdf.set_draw_color(124, 58, 237)
        pdf.set_line_width(0.4)
        pdf.line(20, pdf.get_y(), 190, pdf.get_y())
        pdf.ln(4)

    def body_text(text, color=(200, 190, 230)):
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(*color)
        pdf.multi_cell(0, 6, text)
        pdf.ln(2)

    # ── Executive Summary ──
    section_header("1. Executive Summary")
    surplus_txt = f"SURPLUS of Rs {abs(balance):,.0f}" if balance >= 0 else f"DEFICIT of Rs {abs(balance):,.0f}"
    body_text(
        f"Total Income:      Rs {total_credit:,.0f}\n"
        f"Total Expenses:    Rs {total_debit:,.0f}\n"
        f"Net Position:      {surplus_txt}\n"
        f"Transactions:      {txn_count}\n"
        f"Savings Rate:      {savings_rate:.1f}%\n"
        f"Top Spend Category: {top_cat} (Rs {top_amount:,.0f})"
    )

    # ── Category Breakdown ──
    if cat_spend:
        section_header("2. Category-wise Spending")
        for cat, amt in sorted(cat_spend.items(), key=lambda x: -x[1]):
            pct = (amt / total_debit * 100) if total_debit > 0 else 0
            bar = "=" * int(pct / 3)
            pdf.set_font("Helvetica", "", 10)
            pdf.set_text_color(196, 184, 232)
            pdf.cell(45, 6, f"  {cat}", border=0)
            pdf.cell(30, 6, f"Rs {amt:,.0f}", border=0)
            pdf.cell(15, 6, f"({pct:.1f}%)", border=0)
            pdf.set_text_color(124, 58, 237)
            pdf.cell(0, 6, f" {bar}", ln=True)

    # ── Budget vs Actual ──
    if limits:
        section_header("3. Budget vs Actual Analysis")
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(168, 85, 247)
        pdf.cell(50, 6, "Category", border=0)
        pdf.cell(40, 6, "Budget Limit", border=0)
        pdf.cell(40, 6, "Actual Spend", border=0)
        pdf.cell(0,  6, "Status", ln=True)
        pdf.set_font("Helvetica", "", 10)
        for cat, lim in limits.items():
            if lim <= 0:
                continue
            actual = cat_spend.get(cat, 0)
            status = "OVER" if actual > lim else "OK"
            color  = (239, 68, 68) if actual > lim else (34, 197, 94)
            pdf.set_text_color(196, 184, 232)
            pdf.cell(50, 6, f"  {cat}", border=0)
            pdf.cell(40, 6, f"Rs {lim:,.0f}", border=0)
            pdf.cell(40, 6, f"Rs {actual:,.0f}", border=0)
            pdf.set_text_color(*color)
            pdf.cell(0, 6, status, ln=True)

    # ── AI Recommendations ──
    section_header("4. AI-Powered Recommendations")
    for color, icon, title, body, action in recs:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(168, 85, 247)
        clean_title = title.encode('latin-1', 'replace').decode('latin-1')
        pdf.cell(0, 7, f"  {clean_title}", ln=True)
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(196, 184, 232)
        clean_body = body.replace("₹", "Rs ").encode('latin-1', 'replace').decode('latin-1')
        pdf.multi_cell(0, 5, f"  {clean_body}")
        pdf.set_text_color(100, 100, 160)
        pdf.set_font("Helvetica", "I", 9)
        clean_action = action.replace("₹", "Rs ").encode('latin-1', 'replace').decode('latin-1')
        pdf.cell(0, 5, f"  Action: {clean_action}", ln=True)
        pdf.ln(3)

    # ── Investment Plan ──
    if monthly_surplus > 0:
        section_header("5. Recommended Investment Allocation")
        sip   = int(monthly_surplus * 0.5)
        emerg = int(monthly_surplus * 0.3)
        ppf   = int(monthly_surplus * 0.2)
        rows = [
            ("SIP - Index / Equity Funds", f"Rs {sip:,}", "50%", "Long-term wealth creation (10+ yr)"),
            ("Emergency Fund (Liquid FD)", f"Rs {emerg:,}", "30%", "6-month expense buffer"),
            ("PPF / ELSS (Tax Saving)",    f"Rs {ppf:,}",  "20%", "Section 80C benefit, 15-yr lock-in"),
        ]
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(168, 85, 247)
        pdf.cell(65, 6, "Instrument", border=0)
        pdf.cell(32, 6, "Monthly", border=0)
        pdf.cell(20, 6, "Alloc", border=0)
        pdf.cell(0,  6, "Purpose", ln=True)
        pdf.set_font("Helvetica", "", 10)
        for inst, amt, alloc, purpose in rows:
            pdf.set_text_color(196, 184, 232)
            pdf.cell(65, 6, f"  {inst}", border=0)
            pdf.cell(32, 6, amt, border=0)
            pdf.cell(20, 6, alloc, border=0)
            pdf.set_text_color(136, 136, 180)
            pdf.cell(0, 6, purpose, ln=True)

    # ── Footer ──
    pdf.ln(10)
    pdf.set_draw_color(124, 58, 237)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(80, 80, 100)
    pdf.cell(0, 5, "Generated by AI Powered Finance Advisor  |  For personal use only  |  Not financial advice", ln=True, align="C")
    pdf.cell(0, 5, f"Report Date: {now.strftime('%d %B %Y, %H:%M')}  |  User: {username}", ln=True, align="C")

    return bytes(pdf.output())


col_gen, col_info = st.columns([2, 3])
with col_gen:
    if st.button("🖨️ Generate & Download PDF Report", use_container_width=True):
        with st.spinner("Generating your personalised financial report..."):
            pdf_bytes = generate_pdf()
        if pdf_bytes:
            b64 = base64.b64encode(pdf_bytes).decode()
            fname = f"FinancialReport_{username}_{now.strftime('%Y%m%d')}.pdf"
            href = f'<a class="download-btn" href="data:application/pdf;base64,{b64}" download="{fname}">⬇️ Click to Download PDF</a>'
            st.markdown(href, unsafe_allow_html=True)
            st.success(f"✅ Report ready! File: {fname}")
        else:
            st.error("PDF generation failed. Make sure fpdf2 is installed.")

with col_info:
    st.markdown("""
    <div style='background:rgba(124,58,237,0.08);border:1px solid rgba(124,58,237,0.2);
        border-radius:14px;padding:18px 22px;'>
        <div style='font-family:Syne,sans-serif;font-weight:700;color:#e8e4f0;margin-bottom:10px;font-size:14px;'>
            📋 What's included in your PDF report?
        </div>
        <ul style='color:#888;font-size:13px;line-height:2;margin:0;padding-left:20px;'>
            <li>Executive financial summary</li>
            <li>Category-wise spending breakdown</li>
            <li>Budget vs Actual comparison table</li>
            <li>AI-powered personalised recommendations</li>
            <li>Investment allocation plan (SIP, PPF, Emergency Fund)</li>
            <li>5 &amp; 10-year savings projections</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────── SAVINGS PROJECTION CHART ───────────────────────
if monthly_surplus > 0:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-hdr">📈 Savings Growth Projection (10 Years)</div>', unsafe_allow_html=True)

    years  = list(range(1, 11))
    simple = [monthly_surplus * 12 * y for y in years]
    compnd = [monthly_surplus * 12 * ((1.12**y - 1) / 0.12) for y in years]

    fig_proj = go.Figure()
    fig_proj.add_trace(go.Scatter(x=years, y=simple, name="Simple Savings (No Returns)",
        line=dict(color="#6366f1", width=2, dash="dash"), fill="tozeroy",
        fillcolor="rgba(99,102,241,0.08)"))
    fig_proj.add_trace(go.Scatter(x=years, y=compnd, name="With 12% p.a. Returns (Invested)",
        line=dict(color="#a855f7", width=3), fill="tozeroy",
        fillcolor="rgba(168,85,247,0.12)"))
    fig_proj.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#e8e4f0", font_family="DM Sans",
        legend=dict(font=dict(color="#c4b8e8", size=12)),
        xaxis=dict(title="Years", gridcolor="rgba(255,255,255,0.05)", tickmode="linear"),
        yaxis=dict(title="Projected Value (₹)", gridcolor="rgba(255,255,255,0.05)",
                   tickformat=",.0f"),
        margin=dict(t=20, b=20)
    )
    st.plotly_chart(fig_proj, use_container_width=True)
    st.markdown(f"""
    <div style='color:#555;font-size:11px;text-align:center;margin-top:-10px;'>
        Based on ₹{monthly_surplus:,.0f}/month savings · 12% p.a. compounded return (historical Nifty 50 avg) · for illustration only
    </div>
    """, unsafe_allow_html=True)
