import streamlit as st
import google.generativeai as genai

st.title("Welcome to my streamlit app")
user_input = st.text_area("Ask me anything:")
genai.configure(api_key="AIzaSyDisLLY5QIyq4SPkUzI5W0HQGOCBkloCAc")

model=genai.GenerativeModel("models/gemini-2.5-flash")

if user_input:
    response = model.generate_content(user_input)
    st.write("Response:", response.text)