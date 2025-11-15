
import streamlit as st
import pandas as pd
from streamlit_chat import message
from preprocessing import DataProcessor
from bot import FinancialChatbot
import os

st.set_page_config(page_title="Gemini Financial Advisor Bot", layout="wide")
st.title("Gemini Financial Advisor Chatbot")

if not os.path.exists("processed"):
    os.makedirs("processed")

@st.cache_resource
def get_data(alloc_file, financ_file):
    df_alloc = pd.read_csv(alloc_file)
    df_financial = pd.read_csv(financ_file)
    processor = DataProcessor(df_alloc, df_financial)
    processor.save_processed_data()
    return df_alloc, df_financial

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Gemini API Key", type="password")
    alloc_file = st.file_uploader("Upload target allocations CSV")
    financ_file = st.file_uploader("Upload financial data CSV")

data_ready = False
if alloc_file and financ_file:
    df_alloc, df_financial = get_data(alloc_file, financ_file)
    data_ready = True
    st.sidebar.success("Data loaded!")

if data_ready:
    bot = FinancialChatbot(df_alloc, df_financial, api_key=api_key)

    if "history" not in st.session_state:
        st.session_state.history = []

    user_input = st.chat_input("Ask your financial question...")

    if user_input:
        st.session_state.history.append({"message": user_input, "is_user": True})
        with st.spinner("Thinking..."):
            response, _, _ = bot.generate_response(user_input)
        st.session_state.history.append({"message": response, "is_user": False})

    for idx, chat in enumerate(st.session_state.history):
        message(chat["message"], is_user=chat["is_user"], key=str(idx))
