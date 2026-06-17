import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Powered Finance Advisor — Budget Planner", page_icon="🎯", layout="wide")

if not st.session_state.get("verified"):
    st.switch_page("app.py")

# ===================== STYLES =====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
html, body, .stApp {
    background: #0a0a0f;
    color: #e8e4f0;
    font-family: 'DM Sans', sans-serif;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 0 2rem 2rem !important; max-width: 1100px !important; margin: auto; }
section[data-testid="stSidebar"] { background: #0d0d18 !important; border-right: 1px solid rgba(124,58,237,0.15) !important; }
section[data-testid="stSidebar"] * { color: #c4b8e8 !important; }
section[data-testid="stSidebar"] .stButton > button {
    background: rgba(124,58,237,0.1) !important; border: 1px solid rgba(124,58,237,0.25) !important;
    color: #c4b8e8 !important; width: 100% !important; border-radius: 10px !important;
    margin-bottom: 6px !important; font-size: 14px !important; padding: 10px 16px !important;
}
.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
    color: white !important; border: none !important; border-radius: 10px !important;
    padding: 10px 24px !important; font-family: 'Syne', sans-serif !important; font-weight: 700 !important;
}
.card {
    background: rgba(255,255,255,0.04);
    padding: 18px;
    border-radius: 14px;
    border: 1px solid rgba(124,58,237,0.2);
    margin-bottom: 10px;
}
.metric { font-size: 22px; font-weight: bold; color: #c084fc; }
.stNumberInput input, .stSlider { color: #e8e4f0 !important; }
</style>
""", unsafe_allow_html=True)

# ===================== SIDEBAR =====================
user = st.session_state.get("user", {})
username = user.get("username", "User")

with st.sidebar:
    st.markdown(f"""
    <div style='text-align:center;padding:20px 0 12px;'>
        <div style='font-family:Syne,sans-serif;font-size:11px;font-weight:700;letter-spacing:1.5px;
            text-transform:uppercase;color:#7c3aed;margin-bottom:12px;'>💎 AI Powered Finance Advisor</div>
        <div style='width:52px;height:52px;border-radius:50%;background:linear-gradient(135deg,#7c3aed,#4f46e5);
        display:flex;align-items:center;justify-content:center;margin:auto;font-size:20px;font-weight:800;color:white;
        font-family:Syne,sans-serif;'>{username[0].upper()}</div>
        <div style='margin-top:10px;font-family:Syne,sans-serif;font-weight:700;font-size:16px;color:#e8e4f0;'>{username}</div>
    </div>
    <div style='border-top:1px solid rgba(255,255,255,0.06);margin:0 0 16px;'></div>
    """, unsafe_allow_html=True)
    if st.button("🏠  Home"): st.switch_page("pages/1_Home.py")
    if st.button("📊  Analysis"): st.switch_page("pages/2_Analysis.py")
    if st.button("🔮  Predictions"): st.switch_page("pages/3_Predictions.py")
    if st.button("🤖  AI Chatbot"): st.switch_page("pages/4_Chatbot.py")
    if st.button("🎯  Budget Planner"): st.switch_page("pages/Manual.py")
    if st.button("📄  Financial Report"): st.switch_page("pages/5_Report.py")
    for _ in range(5): st.write("")
    if st.button("🚪  Logout"):
        for k in list(st.session_state.keys()): del st.session_state[k]
        st.switch_page("app.py")

# ===================== CATEGORIES =====================
CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Medical", "Personal"]

CATEGORY_ICONS = {
    "Food": "🍔", "Travel": "✈️", "Shopping": "🛍️",
    "Bills": "💡", "Medical": "🏥", "Personal": "👤"
}

# ===================== LOAD DATA =====================
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("cleaned_transactions.csv")
        return df
    except:
        return None

df = load_data()

# ===================== SMART WEIGHT FUNCTION =====================
def get_smart_weights(df):
    if df is None or df.empty:
        return None
    if "Category" not in df.columns or "Amount" not in df.columns:
        return None
    category_spend = df.groupby("Category")["Amount"].sum()
    total = category_spend.sum()
    if total == 0:
        return None
    return (category_spend / total).to_dict()

# ===================== SESSION =====================
if "limits" not in st.session_state:
    st.session_state["limits"] = {cat: 0 for cat in CATEGORIES}

# ===================== HEADER =====================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style='font-family:Syne,sans-serif;font-size:36px;font-weight:800;
    background:linear-gradient(135deg,#e8e4f0,#a855f7);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:6px;'>
    🎯 Smart Budget Planner
</div>
<div style='color:#888;font-size:15px;margin-bottom:28px;'>AI-powered personalized budgeting — set limits for each category</div>
""", unsafe_allow_html=True)

# ===================== STEP 1 =====================
st.subheader("💰 Step 1: Enter Monthly Income")
income = st.number_input("Your Monthly Income (₹)", min_value=0, step=1000)

# ===================== STEP 2 =====================
st.subheader("📊 Step 2: Set Budget %")
budget_percent = st.slider("How much do you want to spend?", 10, 100, 70)
budget = income * (budget_percent / 100)
st.markdown(f"<div class='metric'>💸 Budget: ₹{budget:,.0f}</div>", unsafe_allow_html=True)

# ===================== STEP 3 =====================
st.subheader("🤖 Step 3: Smart Budget Distribution")
if st.button("✨ Generate Smart Budget"):
    smart_weights = get_smart_weights(df)
    if smart_weights is None:
        st.warning("⚠️ No dataset found. Using default weights.")
        smart_weights = {
            "Food": 0.25, "Travel": 0.15, "Shopping": 0.15,
            "Bills": 0.25, "Medical": 0.10, "Personal": 0.10
        }
    else:
        st.success("✅ AI learned your spending habits!")
    for cat in CATEGORIES:
        weight = smart_weights.get(cat, 0.05)
        st.session_state["limits"][cat] = int(budget * weight)

# ===================== STEP 4 =====================
st.subheader("🛠 Step 4: Adjust Category Limits")
total_allocated = 0
for cat in CATEGORIES:
    col1, col2 = st.columns([3, 2])
    with col1:
        st.markdown(f"**{CATEGORY_ICONS.get(cat)} {cat}**")
    with col2:
        value = st.number_input(
            f"{cat}", min_value=0,
            value=int(st.session_state["limits"][cat]),
            step=500, key=f"limit_{cat}"
        )
        st.session_state["limits"][cat] = value
        total_allocated += value

# ===================== SUMMARY =====================
st.subheader("📋 Budget Summary")
remaining = budget - total_allocated
col1, col2, col3 = st.columns(3)
col1.metric("💸 Budget", f"₹{budget:,.0f}")
col2.metric("📊 Allocated", f"₹{total_allocated:,.0f}")
col3.metric("💰 Remaining", f"₹{remaining:,.0f}")

if total_allocated > budget:
    st.error("🚨 You have exceeded your budget!")
elif remaining < budget * 0.1:
    st.warning("⚠️ Very little budget remaining.")
else:
    st.success("✅ Budget is well balanced.")

# ===================== CATEGORY VIEW =====================
st.subheader("📦 Category Breakdown")
for cat, value in st.session_state["limits"].items():
    st.markdown(f"""
    <div class='card'>
        <b>{CATEGORY_ICONS.get(cat)} {cat}</b><br>
        Limit: ₹{value:,.0f}
    </div>
    """, unsafe_allow_html=True)

# ===================== SAVE & GO HOME =====================
st.markdown("<br>", unsafe_allow_html=True)
col_save, col_reset = st.columns(2)
with col_save:
    if st.button("✅ Save & Go to Home", use_container_width=True):
        # Mark profile as complete
        if "user" in st.session_state:
            st.session_state["user"]["profile_complete"] = True
        st.success("Budget saved!")
        import time; time.sleep(0.8)
        st.switch_page("pages/1_Home.py")
with col_reset:
    if st.button("🔄 Reset All", use_container_width=True):
        for cat in CATEGORIES:
            st.session_state["limits"][cat] = 0
        st.success("Reset successful!")
        st.rerun()

# ===================== INSIGHTS =====================
if df is not None:
    st.subheader("📊 AI Insights")
    top_cat = df.groupby("Category")["Amount"].sum().idxmax()
    st.info(f"💡 You spend most on **{top_cat}**")
