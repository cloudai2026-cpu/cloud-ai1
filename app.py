import streamlit as st
from backend import analyze_text

st.title("Cloud AI — Simple Demo")

user_input = st.text_area("Enter your text")

if st.button("Analyze"):
    result = analyze_text(user_input)
    st.write(result)
