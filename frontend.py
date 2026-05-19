import streamlit as st
import requests

st.set_page_config(
    page_title="AI Healthcare Assistant",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 AI Healthcare Assistant")
st.write("Ask medical questions from your healthcare documents")

question = st.text_input("Enter your question")

if st.button("Ask AI"):

    response = requests.post(
        "http://127.0.0.1:8000/ask",
        json={"question": question}
    )

    answer = response.json()

    st.success(answer["answer"])