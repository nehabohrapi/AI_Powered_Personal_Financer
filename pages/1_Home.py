import streamlit as st

st.set_page_config(page_title="AI Powered Finance Advisor", page_icon="💎", layout="wide")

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
    transition:all 0.25s!important;width:100%!important}
.stButton>button:hover{transform:translateY(-2px)!important;box-shadow:0 8px 24px rgba(124,58,237,0.45)!important}

.stat-card{background:rgba(255,255,255,0.03);border:1px solid rgba(124,58,237,0.2);border-radius:16px;padding:22px;text-align:center;transition:all 0.3s}
.stat-card:hover{border-color:rgba(124,58,237,0.5);transform:translateY(-3px)}
.stat-value{font-family:'Syne',sans-serif;font-size:26px;font-weight:800;color:#a855f7}
.stat-label{color:#888;font-size:13px;margin-top:4px}
.stat-icon{font-size:30px;margin-bottom:10px}

.nav-card{background:rgba(255,255,255,0.03);border:1px solid rgba(124,58,237,0.2);
    border-radius:16px;padding:22px 14px;text-align:center;transition:all 0.25s;margin-bottom:8px}
.nav-card:hover{border-color:rgba(168,85,247,0.5);background:rgba(124,58,237,0.08);transform:translateY(-3px)}
.nav-icon{font-size:30px;margin-bottom:8px}
.nav-title{font-family:'Syne',sans-serif;font-weight:700;font-size:14px;color:#e8e4f0;margin-bottom:5px}
.nav-desc{color:#666;font-size:11px;line-height:1.5}

.feature-card{background:rgba(255,255,255,0.02);border:1px solid rgba(255,255,255,0.06);border-radius:16px;padding:24px 20px;transition:all 0.3s;height:100%}
.feature-card:hover{border-color:rgba(124,58,237,0.4);background:rgba(124,58,237,0.05)}
.feature-icon{font-size:32px;margin-bottom:12px}
.feature-title{font-family:'Syne',sans-serif;font-size:16px;font-weight:700;color:#e8e4f0;margin-bottom:6px}
.feature-desc{color:#888;font-size:13px;line-height:1.6}

.tip-card{background:linear-gradient(135deg,rgba(124,58,237,0.12),rgba(79,70,229,0.08));
    border:1px solid rgba(124,58,237,0.22);border-radius:14px;padding:20px 20px;margin:6px 0}

.cta-banner{background:linear-gradient(135deg,rgba(124,58,237,0.22),rgba(79,70,229,0.16));
    border:1px solid rgba(168,85,247,0.42);border-radius:20px;padding:26px 30px;
    display:flex;align-items:center;gap:20px;margin:0 0 20px}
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

# ─────────────────────── HERO TITLE ───────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown(f"""
<div style='text-align:center;padding:30px 0 8px;'>
    <div style='font-size:11px;letter-spacing:3.5px;text-transform:uppercase;color:#a855f7;
        font-weight:700;font-family:Syne,sans-serif;margin-bottom:14px;'>
        ✦ Personalised · Intelligent · Powerful
    </div>
    <div style='font-family:Syne,sans-serif;font-size:clamp(38px,5.5vw,72px);font-weight:800;
        line-height:1.08;background:linear-gradient(135deg,#ffffff 20%,#a855f7 55%,#6366f1);
        -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:14px;'>
        AI Powered<br>Finance Advisor
    </div>
    <div style='color:#888;font-size:17px;max-width:500px;margin:auto;line-height:1.7;'>
        Welcome back, <span style='color:#a855f7;font-weight:700;'>{username}</span> 👋 —
        Track spending, uncover patterns &amp; get intelligent predictions.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────── 4 NAV TABS ───────────────────────
st.markdown("""<div style='font-family:Syne,sans-serif;font-size:12px;font-weight:700;
    color:#555;letter-spacing:2px;text-transform:uppercase;margin-bottom:14px;'>
    Quick Navigation
</div>""", unsafe_allow_html=True)

nav_cols = st.columns(4, gap="medium")
nav_items = [
    ("📊", "Analysis",          "Upload & analyse\nyour transactions",    "pages/2_Analysis.py"),
    ("🔮", "Predictions",       "AI forecasts for\nnext month",            "pages/3_Predictions.py"),
    ("🤖", "AI Chatbot",        "Ask anything about\nyour finances",        "pages/4_Chatbot.py"),
    ("📄", "Financial Report",  "Download PDF with\nAI recommendations",   "pages/5_Report.py"),
]
for col, (icon, label, desc, page) in zip(nav_cols, nav_items):
    with col:
        st.markdown(f"""<div class='nav-card'>
            <div class='nav-icon'>{icon}</div>
            <div class='nav-title'>{label}</div>
            <div class='nav-desc'>{desc}</div>
        </div>""", unsafe_allow_html=True)
        if st.button(f"Open {label}", key=f"nav_{label}", use_container_width=True):
            st.switch_page(page)

st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────── BUDGET CTA ───────────────────────
if not user.get("profile_complete", False):
    st.markdown("""
    <div class='cta-banner'>
        <div style='font-size:44px;'>🎯</div>
        <div style='flex:1;'>
            <div style='font-family:Syne,sans-serif;font-size:18px;font-weight:800;color:#e8e4f0;margin-bottom:5px;'>
                Set Up Your Budget First!
            </div>
            <div style='color:#a0a0c0;font-size:14px;line-height:1.6;'>
                Open the Budget Planner to set your income, spending limits, and get AI-powered category recommendations.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    _, cb = st.columns([3,1])
    with cb:
        if st.button("🎯 Open Budget Planner", use_container_width=True):
            st.switch_page("pages/Manual.py")
    st.markdown("<div style='color:#444;font-size:12px;margin-top:4px;'>You can set this up anytime via the sidebar.</div>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
else:
    st.markdown("""
    <div style='background:rgba(124,58,237,0.07);border:1px solid rgba(124,58,237,0.18);
        border-radius:14px;padding:14px 20px;margin-bottom:20px;display:flex;align-items:center;gap:14px;'>
        <div style='font-size:26px;'>🎯</div>
        <div>
            <div style='font-family:Syne,sans-serif;font-weight:700;color:#e8e4f0;font-size:14px;'>Budget Planner</div>
            <div style='color:#666;font-size:12px;'>Review or update your monthly budget and category limits.</div>
        </div>
    </div>""", unsafe_allow_html=True)
    if st.button("📋 View / Edit My Budget"):
        st.switch_page("pages/Manual.py")
    st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────── SNAPSHOT ───────────────────────
df = st.session_state.get("transactions")
if df is not None and not df.empty:
    total_credit = df[df["Type"]=="Credit"]["Amount"].sum() if "Type" in df.columns else 0
    total_debit  = df[df["Type"]=="Debit" ]["Amount"].sum() if "Type" in df.columns else df["Amount"].sum()
    balance      = total_credit - total_debit

    st.markdown("""<div style='font-family:Syne,sans-serif;font-size:19px;font-weight:700;
        color:#e8e4f0;margin-bottom:14px;'>📊 Your Financial Snapshot</div>""", unsafe_allow_html=True)
    s1,s2,s3,s4 = st.columns(4)
    for col,icon,val,lbl in [
        (s1,"💹",f"₹{total_credit:,.0f}","Total Income"),
        (s2,"💸",f"₹{total_debit:,.0f}","Total Spent"),
        (s3,"🏦",f"₹{abs(balance):,.0f}","Net Balance"),
        (s4,"📋",str(len(df)),"Transactions"),
    ]:
        with col:
            st.markdown(f"""<div class='stat-card'>
                <div class='stat-icon'>{icon}</div>
                <div class='stat-value'>{val}</div>
                <div class='stat-label'>{lbl}</div>
            </div>""", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

# ─────────────────────── FEATURES ───────────────────────
st.markdown("""<div style='font-family:Syne,sans-serif;font-size:22px;font-weight:800;
    color:#e8e4f0;margin-bottom:16px;'>What This Advisor Can Do</div>""", unsafe_allow_html=True)
c1,c2,c3,c4 = st.columns(4)
for col,(icon,title,desc) in zip([c1,c2,c3,c4],[
    ("📂","Smart Upload","Upload bank PDF or CSV. AI auto-categorizes every transaction instantly."),
    ("📊","Deep Analytics","Interactive charts revealing your true spending patterns and trends."),
    ("🔮","Predictions","ML-powered forecasts tell you where your money goes next month."),
    ("📄","Financial Report","Download a full PDF report with AI investment & savings recommendations."),
]):
    with col:
        st.markdown(f"""<div class='feature-card'>
            <div class='feature-icon'>{icon}</div>
            <div class='feature-title'>{title}</div>
            <div class='feature-desc'>{desc}</div>
        </div>""", unsafe_allow_html=True)

# ─────────────────────── TIPS ───────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""<div style='font-family:Syne,sans-serif;font-size:19px;font-weight:700;
    color:#e8e4f0;margin-bottom:12px;'>💡 Financial Tips</div>""", unsafe_allow_html=True)
t1,t2,t3 = st.columns(3)
for col,(icon,title,tip) in zip([t1,t2,t3],[
    ("🎯","50/30/20 Rule","Allocate 50% to needs, 30% to wants, and 20% to savings and investments."),
    ("📈","Start SIPs Early","Even ₹500/month in a mutual fund can grow to ₹1L+ over 10 years with compound interest."),
    ("🔄","Track Every Rupee","People who track spending save 15–20% more each month on average."),
]):
    with col:
        st.markdown(f"""<div class='tip-card'>
            <div style='font-size:22px;margin-bottom:6px;'>{icon}</div>
            <div style='font-family:Syne,sans-serif;font-weight:700;color:#a855f7;margin-bottom:5px;'>{title}</div>
            <div style='color:#a0a0c0;font-size:13px;line-height:1.6;'>{tip}</div>
        </div>""", unsafe_allow_html=True)
