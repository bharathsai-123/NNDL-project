import streamlit as st
import sys

# Add src folder to Python path
sys.path.append("src")

from predict import predict_language

st.title("🌍 Multi-Language Detection App")
st.write("Enter a sentence and I will detect the language.")

text = st.text_input("Enter text here:")

if st.button("Detect Language"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        lang = predict_language(text)
        st.success(f"Detected Language: {lang}")
