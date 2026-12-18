from pathlib import Path
import math
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Bank Customer Churn Predictor", page_icon="🏦", layout="centered")
st.title("Bank Customer Churn Predictor")
st.write("Estimate the probability that a customer will leave the bank using their account and demographic details.")
@st.cache_resource
def load_model():
    return joblib.load(Path(__file__).resolve().parent / "model.pkl")
try:
    model = load_model()
except Exception as exc:
    st.error(f"Could not load the trained model. Check model.pkl and required library versions. ({exc})")
    st.stop()
st.caption("Academic demonstration only; not a recommendation for real banking decisions.")
with st.form("customer"):
    left, right = st.columns(2)
    with left:
        credit = st.slider("Credit score", 300, 850, 650)
        geography = st.selectbox("Geography", ["France","Germany","Spain"])
        gender = st.selectbox("Gender", ["Female","Male"])
        age = st.slider("Age (years)", 18, 100, 40)
        tenure = st.slider("Tenure (years)", 0, 10, 5)
    with right:
        balance = st.number_input("Account balance ($)", 0.0, 500000.0, 50000.0, step=100.0)
        products = st.slider("Number of products", 1, 4, 2)
        card = st.selectbox("Has credit card?", ["Yes","No"])
        active = st.selectbox("Active member?", ["Yes","No"])
        salary = st.number_input("Estimated salary ($)", 0.0, 300000.0, 75000.0, step=100.0)
    ratio = balance / max(salary,1.0)
    st.caption(f"Derived balance-to-salary ratio: {ratio:,.3f} (calculated automatically)")
    submitted = st.form_submit_button("Predict churn")
if submitted:
    try:
        if not all(math.isfinite(v) and v >= 0 for v in (balance,salary)):
            raise ValueError("Enter valid non-negative financial amounts.")
        row = pd.DataFrame([{"CreditScore":credit,"Geography":geography,"Gender":gender,
            "Age":age,"Tenure":tenure,"Balance":balance,"NumOfProducts":products,
            "HasCrCard":int(card=="Yes"),"IsActiveMember":int(active=="Yes"),
            "EstimatedSalary":salary,"BalanceToSalaryRatio":ratio}])
        prediction = int(model.predict(row)[0])
        probability = float(model.predict_proba(row)[0,list(model.classes_).index(1)])
        if prediction == 1:
            st.warning("Prediction: likely to CHURN")
        else:
            st.success("Prediction: likely to STAY")
        st.metric("Estimated churn probability",f"{probability:.2%}")
        st.progress(probability)
    except Exception as exc:
        st.error(f"Prediction could not be completed. Please check your inputs. ({exc})")
