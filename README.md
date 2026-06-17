# 💎 FinSight AI — Smart Expense Tracker

A production-grade AI-powered expense tracking app built with Streamlit.

---

## 📁 Project Structure

```
expense_tracker/
├── app.py                    # Login page (entry point)
├── requirements.txt
├── .streamlit/
│   ├── config.toml           # Theme config
│   └── secrets.toml          # ← CREATE THIS (see below)
└── pages/
    ├── 1_Home.py             # Dashboard overview
    ├── 2_Analysis.py         # Upload & analyze transactions
    ├── 3_Predictions.py      # AI spending predictions
    └── 4_Chatbot.py          # AI financial advisor chatbot
```

---

## ⚡ Quick Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API keys (create `.streamlit/secrets.toml`)
```toml
ANTHROPIC_API_KEY = "sk-ant-your-key-here"
```

> Get your Anthropic API key at: https://console.anthropic.com

### 3. Configure Email OTP (in `app.py`)
Edit these lines in `app.py`:
```python
ADMIN_EMAIL = "your-gmail@gmail.com"
ADMIN_APP_PASSWORD = "your-gmail-app-password"
```

> Gmail App Password: Google Account → Security → 2FA → App Passwords

### 4. Run the app
```bash
streamlit run app.py
```

---

## 🚀 Features

| Feature | Description |
|---------|-------------|
| 🔐 Login + OTP | Secure email OTP verification |
| 🏠 Home | Dashboard with stats & quick actions |
| 📊 Analysis | Upload PDF/CSV bank statements, auto-categorize |
| 🔮 Predictions | ML-powered spending forecasts with charts |
| 🤖 AI Chatbot | Chat with Claude AI about your finances |
| 🎭 Demo Mode | Try the app with demo data (no upload needed) |

---

## 📂 Supported File Formats

- **PDF**: PhonePe, Paytm, bank statement PDFs
- **CSV**: Any CSV with Description, Amount, Type columns

---

## 💡 Dev Tips

- If email OTP fails, the OTP is shown in the UI for testing
- Click "Load Demo Data" in Analysis to test without a real bank file
- The chatbot works with or without an Anthropic API key (fallback message if no key)
