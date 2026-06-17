import streamlit as st
import json
import os
import hashlib
import time
import re
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

st.set_page_config(
    page_title="FinSight AI",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ===================== CONFIG =====================
ADMIN_EMAIL = "pallavid2802@gmail.com"
ADMIN_APP_PASSWORD = "jplp vnpw ebdn srwa"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
OTP_VALIDITY = 120

USER_DB = "users.json"

# ===================== USER DB FUNCTIONS =====================
def load_users():
    if os.path.exists(USER_DB):
        with open(USER_DB, "r") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_DB, "w") as f:
        json.dump(users, f, indent=2)

def hash_password(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

def register_user(username, email, password):
    users = load_users()
    if username in users:
        return False, "Username already taken."
    if any(u["email"] == email for u in users.values()):
        return False, "Email already registered."
    users[username] = {
        "username": username,
        "email": email,
        "password": hash_password(password),
        "monthly_income": 0,
        "budget_percent": 70,
        "limits": {
            "Food": 0, "Travel": 0, "Shopping": 0,
            "Bills": 0, "Medical": 0, "Personal": 0,
            "Education": 0, "Entertainment": 0, "Fuel": 0
        },
        "profile_complete": False
    }
    save_users(users)
    return True, "Account created!"

def login_user(username, password):
    users = load_users()
    if username not in users:
        return False, "Username not found."
    if users[username]["password"] != hash_password(password):
        return False, "Incorrect password."
    return True, users[username]

# ===================== OTP FUNCTIONS =====================
def generate_otp():
    return str(random.randint(100000, 999999))

def is_valid_email(email):
    return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email)

def send_otp_email(email, otp):
    msg = MIMEMultipart()
    msg["From"] = ADMIN_EMAIL
    msg["To"] = email
    msg["Subject"] = "FinSight AI - OTP Verification"
    body = f"""
    <html><body style="font-family:sans-serif;background:#0a0a0f;color:#e8e4f0;padding:30px">
    <h2 style="color:#7c3aed">FinSight AI</h2>
    <p>Your verification code:</p>
    <h1 style="color:#7c3aed;letter-spacing:8px">{otp}</h1>
    <p style="color:#888">Valid for 2 minutes.</p>
    </body></html>
    """
    msg.attach(MIMEText(body, "html"))
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(ADMIN_EMAIL, ADMIN_APP_PASSWORD)
        server.send_message(msg)
        server.quit()
        return True
    except Exception:
        return False

# ===================== SESSION STATE =====================
defaults = {
    "verified": False,
    "user": {},
    "transactions": None,
    "learned_categories": {},
    "chat_history": [],
    "auth_mode": "login",
    "otp": None,
    "otp_time": None,
    "otp_sent": False,
    "pending_login_user": None,
    "pending_signup_data": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

if not st.session_state.verified:
    st.markdown("""
    <style>
    section[data-testid="stSidebar"] { display: none !important; }
    </style>
    """, unsafe_allow_html=True)

# ===================== GLOBAL CSS =====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
html, body, .stApp { background: #0a0a0f; font-family: 'DM Sans', sans-serif; color: #e8e4f0; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 20px !important; }
.stTextInput input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(124,58,237,0.3) !important;
    border-radius: 10px !important;
    color: #e8e4f0 !important;
    padding: 12px !important;
}
.stTextInput input:focus { border-color: #7c3aed !important; }
.stTextInput label { color: #a0a0c0 !important; }
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #7c3aed, #4f46e5);
    border: none; border-radius: 10px; padding: 12px;
    font-weight: 600; color: white; font-family: 'Syne', sans-serif;
}
div[data-testid="column"] .stButton > button {
    background: transparent !important;
    border: none !important;
    border-radius: 9px !important;
    color: #888 !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    padding: 10px 0 !important;
    box-shadow: none !important;
    transition: all 0.2s !important;
}
div[data-testid="column"] .stButton > button:hover {
    color: #e8e4f0 !important;
    background: rgba(124,58,237,0.15) !important;
}
</style>
""", unsafe_allow_html=True)

# ===================== AUTH PAGE =====================
if not st.session_state.verified:

    st.markdown("""
    <div style='text-align:center; margin-top:30px; margin-bottom:28px;'>
        <div style='font-size:52px;'>💎</div>
        <div style='font-family:Syne,sans-serif; font-size:30px; font-weight:800;
            background:linear-gradient(135deg,#a855f7,#6366f1);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent;'>
            FinSight AI
        </div>
        <div style='color:#888; font-size:13px; margin-top:4px;'>Smart Financial Intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    _, col, _ = st.columns([1.2, 1.6, 1.2])

    with col:

        # Tab row
        tab_col1, tab_col2 = st.columns(2, gap="small")
        with tab_col1:
            login_active = st.session_state.auth_mode == "login"
            btn_style = "background:linear-gradient(135deg,#7c3aed,#4f46e5)!important;color:white!important;box-shadow:0 2px 12px rgba(124,58,237,0.4)!important;" if login_active else ""
            st.markdown(f"""
            <style>
            div[data-testid="column"]:nth-child(1) .stButton > button {{
                {btn_style}
            }}
            </style>""", unsafe_allow_html=True)
            if st.button("🔑  Login", key="tab_login", use_container_width=True):
                st.session_state.auth_mode = "login"
                st.session_state.otp_sent = False
                st.rerun()
        with tab_col2:
            signup_active = st.session_state.auth_mode == "signup"
            btn_style2 = "background:linear-gradient(135deg,#7c3aed,#4f46e5)!important;color:white!important;box-shadow:0 2px 12px rgba(124,58,237,0.4)!important;" if signup_active else ""
            st.markdown(f"""
            <style>
            div[data-testid="column"]:nth-child(2) .stButton > button {{
                {btn_style2}
            }}
            </style>""", unsafe_allow_html=True)
            if st.button("✨  Sign Up", key="tab_signup", use_container_width=True):
                st.session_state.auth_mode = "signup"
                st.session_state.otp_sent = False
                st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)

        # ══════════════════ LOGIN FLOW ══════════════════
        if st.session_state.auth_mode == "login":
            st.markdown("<div style='color:#a855f7;font-size:18px;font-weight:700;margin-bottom:16px;'>Welcome Back</div>", unsafe_allow_html=True)

            if not st.session_state.otp_sent:
                with st.form("login_form"):
                    username = st.text_input("Username", placeholder="your_username")
                    password = st.text_input("Password", type="password", placeholder="••••••••")
                    submit = st.form_submit_button("Send OTP →", use_container_width=True)
                    if submit:
                        if not username or not password:
                            st.error("Please fill all fields.")
                        else:
                            ok, result = login_user(username, password)
                            if ok:
                                otp = generate_otp()
                                sent = send_otp_email(result["email"], otp)
                                st.session_state.otp = otp
                                st.session_state.otp_time = time.time()
                                st.session_state.pending_login_user = result
                                st.session_state.otp_sent = True
                                if sent:
                                    st.success(f"OTP sent to {result['email']}")
                                else:
                                    st.info(f"[DEV MODE] OTP: {otp}")
                                st.rerun()
                            else:
                                st.error(result)
            else:
                pending = st.session_state.pending_login_user or {}
                st.markdown(f"<p style='color:#a855f7;font-size:14px;text-align:center;'>OTP sent to <b>{pending.get('email','your email')}</b></p>", unsafe_allow_html=True)
                with st.form("login_otp_form"):
                    otp_input = st.text_input("Enter 6-digit OTP", placeholder="000000", max_chars=6)
                    verify = st.form_submit_button("Verify & Login →", use_container_width=True)
                    if verify:
                        if time.time() - st.session_state.otp_time > OTP_VALIDITY:
                            st.error("OTP expired. Please go back and try again.")
                            st.session_state.otp_sent = False
                        elif otp_input == st.session_state.otp:
                            st.session_state.verified = True
                            st.session_state.user = pending
                            if "limits" in pending:
                                st.session_state["limits"] = pending["limits"]
                            st.success("Login successful!")
                            time.sleep(0.8)
                            st.switch_page("pages/1_Home.py")
                        else:
                            st.error("Incorrect OTP.")
                if st.button("← Back", key="back_login"):
                    st.session_state.otp_sent = False
                    st.rerun()

            st.markdown("<div style='color:#555;font-size:12px;text-align:center;margin-top:12px;'>New here? Switch to Sign Up above.</div>", unsafe_allow_html=True)

        # ══════════════════ SIGNUP FLOW ══════════════════
        else:
            st.markdown("<div style='color:#a855f7;font-size:18px;font-weight:700;margin-bottom:16px;'>Create Account</div>", unsafe_allow_html=True)

            if not st.session_state.otp_sent:
                with st.form("signup_form"):
                    new_username = st.text_input("Choose Username", placeholder="e.g. rahul_2025")
                    new_email = st.text_input("Email Address", placeholder="you@email.com")
                    new_password = st.text_input("Password", type="password", placeholder="Min 6 characters")
                    confirm_password = st.text_input("Confirm Password", type="password", placeholder="Repeat password")
                    submit_signup = st.form_submit_button("Send OTP →", use_container_width=True)
                    if submit_signup:
                        if not new_username or not new_email or not new_password or not confirm_password:
                            st.error("Please fill all fields.")
                        elif len(new_username) < 3:
                            st.error("Username must be at least 3 characters.")
                        elif not is_valid_email(new_email):
                            st.error("Invalid email address.")
                        elif len(new_password) < 6:
                            st.error("Password must be at least 6 characters.")
                        elif new_password != confirm_password:
                            st.error("Passwords do not match.")
                        else:
                            users = load_users()
                            if new_username in users:
                                st.error("Username already taken.")
                            elif any(u["email"] == new_email for u in users.values()):
                                st.error("Email already registered.")
                            else:
                                otp = generate_otp()
                                sent = send_otp_email(new_email, otp)
                                st.session_state.otp = otp
                                st.session_state.otp_time = time.time()
                                st.session_state.pending_signup_data = {
                                    "username": new_username,
                                    "email": new_email,
                                    "password": new_password
                                }
                                st.session_state.otp_sent = True
                                if sent:
                                    st.success(f"OTP sent to {new_email}")
                                else:
                                    st.info(f"[DEV MODE] OTP: {otp}")
                                st.rerun()
            else:
                pending = st.session_state.pending_signup_data or {}
                st.markdown(f"<p style='color:#a855f7;font-size:14px;text-align:center;'>OTP sent to <b>{pending.get('email','your email')}</b></p>", unsafe_allow_html=True)
                with st.form("signup_otp_form"):
                    otp_input = st.text_input("Enter 6-digit OTP", placeholder="000000", max_chars=6)
                    verify = st.form_submit_button("Verify & Create Account →", use_container_width=True)
                    if verify:
                        if time.time() - st.session_state.otp_time > OTP_VALIDITY:
                            st.error("OTP expired. Please go back and try again.")
                            st.session_state.otp_sent = False
                        elif otp_input == st.session_state.otp:
                            ok, msg = register_user(pending["username"], pending["email"], pending["password"])
                            if ok:
                                st.success("Account created! Please log in.")
                                time.sleep(1)
                                st.session_state.auth_mode = "login"
                                st.session_state.otp_sent = False
                                st.session_state.pending_signup_data = None
                                st.rerun()
                            else:
                                st.error(msg)
                        else:
                            st.error("Incorrect OTP.")
                if st.button("← Back", key="back_signup"):
                    st.session_state.otp_sent = False
                    st.rerun()

            st.markdown("<div style='color:#555;font-size:12px;text-align:center;margin-top:12px;'>Already have an account? Switch to Login above.</div>", unsafe_allow_html=True)

else:
    st.switch_page("pages/1_Home.py")
