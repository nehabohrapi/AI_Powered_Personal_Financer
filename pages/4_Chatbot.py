










import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Expense Chatbot", layout="wide")

st.title("💰 AI Finance Chatbot (Connected)")

# =========================
# GET DATA FROM ANALYSIS PAGE
# =========================
df = st.session_state.get("transactions")

# =========================
# CHECK DATA
# =========================
if df is None or df.empty:
    st.warning("⚠ No data found. Please upload file in Analysis page first.")
    st.stop()

# =========================
# CLEAN SAFETY
# =========================
df["Description"] = df["Description"].astype(str)

# =========================
# CHATBOT ENGINE
# =========================
def chatbot(df, query):
    q = query.lower()

    # TOTAL SPENT
    if "total" in q or "spent" in q:
        return f"💸 Total spent: ₹{df['Amount'].sum():,.2f}"

    # TOTAL INCOME
    if "income" in q or "credit" in q:
        return f"💰 Total income: ₹{df['Amount'].sum():,.2f}"

    # BALANCE
    if "balance" in q:
        return f"🏦 Balance: ₹{df['Amount'].sum():,.2f}"

    # HIGHEST EXPENSE
    if "highest" in q or "max" in q:
        row = df.loc[df["Amount"].idxmax()]
        return f"🔥 Highest expense: ₹{row['Amount']:.2f} → {row['Description']}"

    # FOOD
    if "food" in q:
        food = df[df["Description"].str.lower().str.contains("zomato|swiggy|food", na=False)]
        return f"🍔 Food spending: ₹{food['Amount'].sum():,.2f}"

    # TRAVEL
    if "travel" in q:
        travel = df[df["Description"].str.lower().str.contains("uber|ola|rapido", na=False)]
        return f"🚕 Travel spending: ₹{travel['Amount'].sum():,.2f}"

    # CATEGORY WISE
    if "shopping" in q:
        shop = df[df["Description"].str.lower().str.contains("amazon|flipkart|myntra", na=False)]
        return f"🛍 Shopping: ₹{shop['Amount'].sum():,.2f}"

    return "Try: total, income, balance, highest, food, travel, shopping"

# =========================
# UI
# =========================
st.success(f"Loaded {len(df)} transactions from Analysis page")

st.dataframe(df)

st.subheader("🤖 Ask your Finance Assistant")

query = st.text_input("Ask something (e.g. total spent, highest expense, balance)")

if query:
    response = chatbot(df, query)
    st.markdown(f"**Bot:** {response}")
