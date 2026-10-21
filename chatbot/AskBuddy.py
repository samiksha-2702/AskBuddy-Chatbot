from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

llm = ChatGoogleGenerativeAI(model = "gemini-3.1-flash-lite")

st.title("AskBuddy! : AI QnA Bot")
st.markdown("QnA bot usig LangChain and Google Gemini")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = message["role"]
    context = message["context"]
    st.chat_message(role).markdown(context)

query = st.chat_input("Ask anything ?")
if query:
    st.session_state.messages.append({"role":"user", "context" : query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)
    st.chat_message("assistant").markdown(res.text)
    st.session_state.messages.append({"role":"assistant", "context" : res.text})