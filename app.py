
import streamlit as st

from src.agent import run_agent
from src.memory import load_memory, clear_memory


st.set_page_config(
    page_title="TaskPilot AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 TaskPilot AI")
st.caption("Your personal AI task execution agent")

# Display conversation history
if "messages" not in st.session_state:
    st.session_state.messages = load_memory()

# Clear conversation
if st.sidebar.button("Clear Conversation"):
    clear_memory()
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("What would you like me to do?")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("TaskPilot is thinking..."):
            try:
                response = run_agent(user_input)
                st.write(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")
