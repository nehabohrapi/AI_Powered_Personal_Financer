import streamlit as st
import pdfplumber
import pandas as pd
import re
import plotly.express as px
import plotly.graph_objects as go
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

st.set_page_config(page_title="FinSight — Analysis", page_icon="📊", layout="wide")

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
.stButton > button { background: linear-gradient(135deg,#7c3aed,#4f46e5) !important; color:white !important; border:none !important; border-radius:10px !important; padding:10px 24px !important; font-weight:700 !important; }
.page-title { font-family:Syne,sans-serif; font-size:36px; font-weight:800; background:linear-gradient(135deg,#e8e4f0,#a855f7); -webkit-background-clip:text; -webkit-text-fill-color:transparent; margin-bottom:6px; }
.page-sub { color:#888; font-size:15px; margin-bottom:32px; }
.metric-box { background:rgba(255,255,255,0.03); border:1px solid rgba(124,58,237,0.2); border-radius:16px; padding:20px 24px; text-align:center; }
.metric-val { font-family:Syne,sans-serif; font-size:26px; font-weight:800; color:#a855f7; }
.metric-lbl { color:#888; font-size:13px; margin-top:4px; }
.section-title { font-family:Syne,sans-serif; font-size:20px; font-weight:700; color:#e8e4f0; margin:32px 0 16px; border-left:3px solid #7c3aed; padding-left:12px; }
div[data-testid="stFileUploader"] { background:rgba(124,58,237,0.05) !important; border:2px dashed rgba(124,58,237,0.3) !important; border-radius:16px !important; padding:24px !important; }
.budget-warn { background:rgba(239,68,68,0.1); border:1px solid rgba(239,68,68,0.3); border-radius:12px; padding:16px; margin:8px 0; }
.budget-ok { background:rgba(34,197,94,0.1); border:1px solid rgba(34,197,94,0.3); border-radius:12px; padding:16px; margin:8px 0; }
</style>
"""
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ===================== ML MODEL =====================
BRAND_CATEGORIES = {
    "Food": ["zomato","swiggy","dominos","pizza","cafe","chai","food","hotel","restaurant","blinkit","instamart","dailyneeds"],
    "Shopping": ["amazon","flipkart","myntra","ajio","meesho","shopping","sale","store"],
    "Travel": ["uber","ola","rapido","metro","irctc","rail","bus","flight","makemytrip","redbus"],
    "Bills": ["electricity","airtel","jio","recharge","bill","bsnl","prepaid","postpaid","broadband","water"],
    "Medical": ["hospital","clinic","medicine","apollo","pharmacy","health","doctor"],
    "Entertainment": ["netflix","spotify","youtube","hotstar","prime","bookmyshow"],
    "Education": ["school","college","fees","course","vidhyarthi","institute","tuition","coaching","udemy"],
    "Fuel": ["petrol","diesel","fuel","pump"],
    "Rent": ["rent","landlord","housing","pg","hostel"],
}

TRAIN_DATA = [
    "paid to zomato food order","swiggy online food delivery","restaurant payment","chai shop",
    "uber trip payment","ola ride","metro ticket","maharashtra metro rail",
    "amazon purchase","flipkart order","shopping mall","myntra clothes",
    "jio prepaid recharge","airtel recharge","electricity bill payment","bsnl bill",
    "college fees payment","vidhyarthi corner books","course fee","tuition fee",
    "hospital bill","medical store payment","apollo pharmacy",
    "petrol pump payment","diesel payment",
    "netflix subscription","spotify premium","hotstar subscription",
    "rent payment landlord","pg accommodation",
]
TRAIN_LABELS = [
    "Food","Food","Food","Food",
    "Travel","Travel","Travel","Travel",
    "Shopping","Shopping","Shopping","Shopping",
    "Bills","Bills","Bills","Bills",
    "Education","Education","Education","Education",
    "Medical","Medical","Medical",
    "Fuel","Fuel",
    "Entertainment","Entertainment","Entertainment",
    "Rent","Rent",
]

@st.cache_resource
def train_model():
    vec = TfidfVectorizer()
    X = vec.fit_transform(TRAIN_DATA)
    mdl = MultinomialNB()
    mdl.fit(X, TRAIN_LABELS)
    return vec, mdl

vectorizer, model = train_model()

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
        font-family:Syne,sans-serif;'>
        {username[0].upper()}</div>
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

# ===================== HELPERS =====================
def extract_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"
    return text

def clean(text):
    text = str(text).lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    return re.sub(r'\s+', ' ', text).strip()

def extract_date(txn):
    for p in [r"\d{1,2}\s*[A-Za-z]{3,9},\s*\d{4}", r"\d{1,2}\s*[A-Za-z]{3,9}\s*\d{4}"]:
        m = re.search(p, txn)
        if m: return m.group()
    return None

def extract_time(txn):
    m = re.search(r"(\d{1,2}:\d{2}\s*[APap][Mm])", txn)
    return m.group(1) if m else None

def parse(text):
    data = []
    last_date = None
    text = text.replace("\n", " ").replace("Paidto", "Paid to").replace("Receivedfrom", "Received from")
    transactions = re.split(r'(?=Paid to|Received from|Sent to)', text)
    for txn in transactions:
        txn = txn.strip()
        if len(txn) < 8: continue
        date = extract_date(txn)
        if date: last_date = date
        else: date = last_date
        time_val = extract_time(txn)
        amt_match = re.findall(r'₹\s?([\d,]+\.?\d*)', txn)
        if not amt_match: continue
        amt = float(amt_match[-1].replace(",", ""))
        lower = txn.lower()
        if "received from" in lower: txn_type = "Credit"
        elif "paid to" in lower or "sent to" in lower: txn_type = "Debit"
        else: continue
        desc = re.sub(r'₹\s?[\d,\.]+', '', txn)
        desc = re.sub(r'UPI Transaction ID:.*', '', desc)
        desc = re.sub(r'\d{1,2}:\d{2}\s*[APap][Mm]', '', desc)
        desc = re.sub(r'\d{1,2}\s*[A-Za-z]{3,9},?\s*\d{4}', '', desc)
        desc = re.sub(r'(Paid to|Received from|Sent to)', '', desc, flags=re.I)
        desc = clean(desc)
        data.append({"Date": date, "Time": time_val, "Description": desc, "Amount": amt, "Type": txn_type})
    return pd.DataFrame(data)

def categorize(desc, amount):
    if desc in st.session_state.get("learned_categories", {}):
        return st.session_state["learned_categories"][desc]
    vec = vectorizer.transform([desc])
    pred = model.predict(vec)[0]
    prob = model.predict_proba(vec).max()
    if prob > 0.4:
        return pred
    for cat, keys in BRAND_CATEGORIES.items():
        if any(k in desc for k in keys):
            return cat
    if amount < 30:
        return "Personal"
    return "Uncategorized"

# ===================== PAGE =====================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("<div class='page-title'>Transaction Analysis</div>", unsafe_allow_html=True)
st.markdown("<div class='page-sub'>Upload your GPay PDF for AI-powered expense insights</div>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("📂 Upload GPay PDF Statement", type=["pdf"])

if uploaded_file:
    with st.spinner("🔍 Processing your transactions..."):
        try:
            text = extract_text(uploaded_file)
            df = parse(text)
            if not df.empty:
                df["Category"] = df.apply(lambda r: categorize(r["Description"], r["Amount"]), axis=1)
                st.session_state["transactions"] = df
                st.success(f"✅ Loaded {len(df)} transactions successfully!")
            else:
                st.error("No transactions found. Please check your PDF format.")
        except Exception as e:
            st.error(f"Error parsing file: {e}")

df = st.session_state.get("transactions")

if df is not None and not df.empty:
    total_credit = df[df["Type"]=="Credit"]["Amount"].sum()
    total_debit = df[df["Type"]=="Debit"]["Amount"].sum()
    balance = total_credit - total_debit

    c1, c2, c3, c4 = st.columns(4)
    for col, (lbl, val, clr) in zip([c1,c2,c3,c4], [
        ("💚 Income", f"₹{total_credit:,.0f}", "#22c55e"),
        ("❤️ Spent", f"₹{total_debit:,.0f}", "#ef4444"),
        ("🏦 Balance", f"₹{abs(balance):,.0f}", "#22c55e" if balance>=0 else "#ef4444"),
        ("📋 Transactions", str(len(df)), "#a855f7"),
    ]):
        with col:
            st.markdown(f"""
            <div class='metric-box'>
                <div class='metric-val' style='color:{clr}'>{val}</div>
                <div class='metric-lbl'>{lbl}</div>
            </div>""", unsafe_allow_html=True)

    # ===== BUDGET vs ACTUAL =====
    limits = st.session_state.get("limits", {})
    if any(limits.values()):
        st.markdown("<div class='section-title'>🎯 Budget vs Actual Spending</div>", unsafe_allow_html=True)
        debit_df = df[df["Type"]=="Debit"]
        cat_actual = debit_df.groupby("Category")["Amount"].sum()
        budget_rows = []
        for cat, limit in limits.items():
            actual = cat_actual.get(cat, 0)
            status = "✅ OK" if actual <= limit else "⚠️ OVER"
            budget_rows.append({"Category": cat, "Budget ₹": limit, "Actual ₹": round(actual,2), "Status": status})
        bdf = pd.DataFrame(budget_rows)
        st.dataframe(bdf, use_container_width=True)

        # Warn about over-budget categories
        over = [r for r in budget_rows if r["Actual ₹"] > r["Budget ₹"] and r["Budget ₹"] > 0]
        if over:
            for r in over:
                st.markdown(f"""
                <div class='budget-warn'>
                    🚨 <b>{r['Category']}</b> over budget by ₹{r['Actual ₹']-r['Budget ₹']:,.0f}
                    (Spent ₹{r['Actual ₹']:,.0f} / Budget ₹{r['Budget ₹']:,.0f})
                </div>""", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>📊 Spending by Category</div>", unsafe_allow_html=True)
    debit_df = df[df["Type"]=="Debit"]
    if not debit_df.empty:
        summary = debit_df.groupby("Category")["Amount"].sum().sort_values(ascending=False).reset_index()
        col1, col2 = st.columns(2)
        with col1:
            fig = px.bar(summary, x="Category", y="Amount",
                         color="Amount", color_continuous_scale=["#4f46e5","#7c3aed","#a855f7","#c084fc"],
                         template="plotly_dark")
            fig.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                              font_color="#e8e4f0", showlegend=False, coloraxis_showscale=False,
                              margin=dict(l=0,r=0,t=20,b=0), height=320)
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            fig2 = px.pie(summary, values="Amount", names="Category", hole=0.5,
                          color_discrete_sequence=px.colors.sequential.Purples_r)
            fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                               font_color="#e8e4f0", margin=dict(l=0,r=0,t=20,b=0), height=320)
            st.plotly_chart(fig2, use_container_width=True)

    # Daily trend
    st.markdown("<div class='section-title'>📅 Daily Spending Trend</div>", unsafe_allow_html=True)
    if not debit_df.empty and "Date" in debit_df.columns:
        daily = debit_df[debit_df["Date"].notna()].groupby("Date")["Amount"].sum().reset_index()
        fig3 = px.line(daily, x="Date", y="Amount", markers=True, template="plotly_dark")
        fig3.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                           font_color="#e8e4f0", height=300, margin=dict(l=0,r=0,t=20,b=0))
        fig3.update_traces(line_color="#a855f7")
        st.plotly_chart(fig3, use_container_width=True)

    # All transactions
    st.markdown("<div class='section-title'>📋 All Transactions</div>", unsafe_allow_html=True)
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        type_filter = st.selectbox("Filter by Type", ["All","Debit","Credit"])
    with col_f2:
        cat_filter = st.selectbox("Filter by Category", ["All"] + sorted(df["Category"].unique().tolist()))
    filtered = df.copy()
    if type_filter != "All": filtered = filtered[filtered["Type"]==type_filter]
    if cat_filter != "All": filtered = filtered[filtered["Category"]==cat_filter]
    st.dataframe(filtered, use_container_width=True, height=320)

    # Fix uncategorized
    uncategorized = df[df["Category"]=="Uncategorized"]
    if not uncategorized.empty:
        st.markdown("<div class='section-title'>🧠 Fix Uncategorized Transactions</div>", unsafe_allow_html=True)
        for i, row in uncategorized.iterrows():
            col1, col2, col3 = st.columns([4,2,1])
            with col1:
                st.markdown(f"<span style='color:#c4b8e8'>{row['Description'][:60]}</span> → <span style='color:#a855f7'>₹{row['Amount']:,.0f}</span>", unsafe_allow_html=True)
            with col2:
                new_cat = st.selectbox("", list(BRAND_CATEGORIES.keys())+["Rent","Personal","Other"], key=f"m_{i}")
            with col3:
                if st.button("Save", key=f"s_{i}"):
                    if "learned_categories" not in st.session_state:
                        st.session_state["learned_categories"] = {}
                    st.session_state["learned_categories"][row["Description"]] = new_cat
                    st.session_state["transactions"].loc[i, "Category"] = new_cat
                    st.rerun()

else:
    st.markdown("""
    <div style='text-align:center;padding:80px 20px;'>
        <div style='font-size:64px;margin-bottom:16px;'>📂</div>
        <div style='font-family:Syne,sans-serif;font-size:24px;font-weight:700;color:#555;'>No Data Yet</div>
        <div style='color:#444;margin-top:8px;'>Upload your GPay PDF statement above to get started</div>
    </div>
    """, unsafe_allow_html=True)
