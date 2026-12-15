import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Streamlit Chat", page_icon="💬")
st.title("Chatbot")

client = OpenAI(api_key=st.secrets["OPEN_API_KEY"])


