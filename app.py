from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "transactions.csv"
FEATURES = ["amount", "hour", "location_change_km", "device_trust_score", "failed_attempts", "account_age_days", "transaction_type"]

st.set_page_config(page_title="Payment Fraud Detection", page_icon="🛡️", layout="wide")
st.markdown("""
<style>
.stApp {background:#f5f7fb;}
[data-testid="stSidebar"] {background:#14213d;}
[data-testid="stSidebar"] * {color:white !important;}
h1, h2, h3 {color:#14213d;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}. Make sure data/transactions.csv is uploaded to GitHub.")
    frame = pd.read_csv(DATA_FILE)
    required = set(FEATURES + ["is_fraud", "transaction_id"])
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")
    return frame

@st.cache_resource
def build_model(frame):
    x = frame[FEATURES]
    y = frame["is_fraud"].astype(int)
    prep = ColumnTransformer([("type", OneHotEncoder(handle_unknown="ignore"), ["transaction_type"])], remainder="passthrough")
    model = Pipeline([("prep", prep), ("rf", RandomForestClassifier(n_estimators=160, max_depth=12, class_weight="balanced", random_state=42))])
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42, stratify=y)
    model.fit(x_train, y_train)
    predicted = model.predict(x_test)
    scores = {
        "accuracy": accuracy_score(y_test, predicted),
        "precision": precision_score(y_test, predicted, zero_division=0),
        "recall": recall_score(y_test, predicted, zero_division=0),
        "matrix": confusion_matrix(y_test, predicted),
    }
    return model, scores

try:
    data = load_data()
    model, scores = build_model(data)
except Exception as exc:
    st.error(f"The app could not start: {exc}")
    st.info("Check that data/transactions.csv exists in the GitHub repository and requirements.txt is present.")
    st.stop()

if "live_history" not in st.session_state:
    st.session_state.live_history = []

st.sidebar.title("🛡️ FraudGuard AI")
st.sidebar.caption("Digital payment risk monitoring")
page = st.sidebar.radio("NAVIGATION", ["Dashboard", "Live Detection", "Transaction History", "Dataset Explorer", "Model Performance"])
st.sidebar.markdown("---")
st.sidebar.caption("Academic demonstration • Synthetic data")

if page == "Dashboard":
    st.title("Live Digital Payment Fraud Detection")
    st.caption("Monitor sample payment activity and identify potentially suspicious transactions.")
    total = len(data)
    fraud_total = int(data["is_fraud"].sum())
    legitimate_total = total - fraud_total
    a, b, c, d = st.columns(4)
    a.metric("Total transactions", f"{total:,}")
    b.metric("Potential fraud records", f"{fraud_total:,}")
    c.metric("Legitimate records", f"{legitimate_total:,}")
    d.metric("Sample fraud rate", f"{fraud_total / total * 100:.1f}%")
    left, right = st.columns(2)
    with left:
        chart_data = pd.DataFrame({"Status": ["Legitimate", "Potential fraud"], "Count": [legitimate_total, fraud_total]})
        st.plotly_chart(px.pie(chart_data, names="Status", values="Count", hole=0.55, title="Sample transaction split"), use_container_width=True)
    with right:
        by_type = data.groupby("transaction_type", as_index=False)["is_fraud"].sum().rename(columns={"is_fraud": "Potential fraud records"})
        st.plotly_chart(px.bar(by_type, x="transaction_type", y="Potential fraud records", title="Sample fraud records by payment type"), use_container_width=True)
    st.subheader("Recent sample records")
    st.dataframe(data.tail(10), use_container_width=True, hide_index=True)

elif page == "Live Detection":
    st.title("Live Transaction Detection")
    st.caption("Enter sample transaction details to estimate a fraud-risk score.")
    st.warning("Demo only: this is not connected to a bank, UPI service, or payment gateway. Do not use it to approve or block real payments.")
    with st.form("transaction_form"):
        c1, c2, c3 = st.columns(3)
        with c1:
            amount = st.number_input("Transaction amount (₹)", min_value=1.0, max_value=1_000_000.0, value=1500.0, step=100.0)
            hour = st.slider("Transaction hour", 0, 23, 14)
            transaction_type = st.selectbox("Payment type", ["UPI", "Card", "Wallet", "Net Banking"])
        with c2:
            distance = st.number_input("Location change (km)", min_value=0.0, max_value=1000.0, value=2.0, step=1.0)
            trust = st.slider("Device trust score", 0, 100, 85)
        with c3:
            failed = st.number_input("Failed attempts", min_value=0, max_value=20, value=0, step=1)
            age = st.number_input("Account age (days)", min_value=1, max_value=10000, value=500, step=10)
        submitted = st.form_submit_button("Analyze transaction", use_container_width=True)
    if submitted:
        row = pd.DataFrame([{"amount": amount, "hour": hour, "location_change_km": distance, "device_trust_score": trust, "failed_attempts": failed, "account_age_days": age, "transaction_type": transaction_type}])
        probability = float(model.predict_proba(row)[0][1])
        result = "Potential Fraud" if probability >= 0.5 else "Likely Legitimate"
        st.session_state.live_history.insert(0, {"transaction_id": f"LIVE-{len(st.session_state.live_history)+1:04d}", **row.iloc[0].to_dict(), "fraud_risk_percent": round(probability * 100, 1), "prediction": result})
        x, y = st.columns(2)
        with x:
            st.metric("Estimated fraud risk", f"{probability * 100:.1f}%")
            st.progress(probability)
        with y:
            if probability >= 0.5:
                st.error("⚠️ Potential Fraud")
            else:
                st.success("✅ Likely Legitimate")
            st.caption("This is a model estimate, not proof that a transaction is fraudulent.")

elif page == "Transaction History":
    st.title("Transaction History")
    if st.session_state.live_history:
        history = pd.DataFrame(st.session_state.live_history)
        st.dataframe(history, use_container_width=True, hide_index=True)
        st.download_button("Download session history CSV", history.to_csv(index=False), "session_transaction_history.csv", "text/csv")
        if st.button("Clear session history"):
            st.session_state.live_history = []
            st.rerun()
    else:
        st.info("No transactions analyzed in this session yet. Open Live Detection to test one.")

elif page == "Dataset Explorer":
    st.title("Dataset Explorer")
    st.caption(f"{len(data):,} synthetic records • {len(data.columns)} columns")
    search = st.text_input("Search by transaction ID")
    shown = data[data["transaction_id"].astype(str).str.contains(search, case=False, na=False)] if search else data
    st.dataframe(shown, use_container_width=True, hide_index=True)
    st.download_button("Download transactions.csv", data.to_csv(index=False), "transactions.csv", "text/csv")

elif page == "Model Performance":
    st.title("Model Performance")
    st.caption("Evaluation on a held-out test split of the included synthetic dataset.")
    a, b, c = st.columns(3)
    a.metric("Accuracy", f"{scores['accuracy'] * 100:.1f}%")
    b.metric("Precision", f"{scores['precision'] * 100:.1f}%")
    c.metric("Recall", f"{scores['recall'] * 100:.1f}%")
    st.subheader("Confusion matrix")
    matrix = pd.DataFrame(scores["matrix"], index=["Actual legitimate", "Actual fraud"], columns=["Predicted legitimate", "Predicted fraud"])
    st.dataframe(matrix, use_container_width=True)
    st.markdown("**Algorithm:** Random Forest Classifier  \n**Preprocessing:** One-hot encoding for payment type  \n**Train/test split:** 80% / 20%  \n**Class handling:** Balanced class weights")
    st.info("All metrics are based on synthetic educational data and do not represent real-world banking performance.")
