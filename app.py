import streamlit as st
# from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# load_dotenv()
SYSTEM_PROMPT = "You are a helpful tutor. Keep your answers short."

st.set_page_config(
    page_title="My Chatbot",
    page_icon="💬",
)
st.title(" 💬 My Chatbot")

#------ Sidebar ------
with st.sidebar:
    st.header("Settings")

    model = st.selectbox(
        "Model",
        ("openai/gpt-oss-20b", "openai/gpt-oss-120b", "qwen/qwen3.8-27b"),
    )

    if st.button("Clear Chat"):
        st.session_state.messages = [("system", SYSTEM_PROMPT)]

llm = init_chat_model(f"groq:{model}")

#------ Chat History ------
if "messages" not in st.session_state:
    st.session_state.messages = [("system", SYSTEM_PROMPT)]

# Show the conversation so far (Skip the system prompt)
for role, message in st.session_state.messages[1:]:
    with st.chat_message(role):
        st.markdown(message)

#------ New Message ------
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append(("user", user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        # reply = llm.invoke(st.session_state.messages).text
        # st.markdown(reply)

        #----- Streaming response -----
        response = llm.stream(st.session_state.messages)
        reply = st.write_stream(chunk.text for chunk in response)

    st.session_state.messages.append(("assistant", reply))