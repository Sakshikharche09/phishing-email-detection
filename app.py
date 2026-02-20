import streamlit as st
import joblib
import re

# Load saved model and vectorizer
model = joblib.load("phishing_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'\W', ' ', text)
    return text

# App UI
st.set_page_config(page_title="Phishing Detection", page_icon="🛡")

st.title("🛡 AI-Based Phishing Email Detection System")
st.write("Paste your email content below to check if it is Safe or Phishing.")

email_text = st.text_area("Enter Email Content Here")

if st.button("Predict"):
    if email_text.strip() == "":
        st.warning("Please enter some email text.")
    else:
        cleaned = clean_text(email_text)
        vectorized = vectorizer.transform([cleaned])
        prediction = model.predict(vectorized)[0]
        probability = model.predict_proba(vectorized)[0]

        confidence = max(probability) * 100

        if prediction == 1:
            st.error(f"⚠ This Email is PHISHING ({confidence:.2f}% confidence)")
        else:
            st.success(f"✅ This Email is SAFE ({confidence:.2f}% confidence)")