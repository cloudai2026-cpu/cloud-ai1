import streamlit as st
from backend import analyze_text

st.title("Cloud AI App")

user_question = st.text_input("Ask anything:")

if st.button("Submit"):
    answer = analyze_text(user_question)
    st.write(answer)
