import streamlit as st
from chains.assistant import ask_assistant

st.set_page_config(
    page_title="LangChain AI Assistant",
    page_icon="🦜",
    layout="centered"
)

st.title("🦜 LangChain AI Assistant")
st.caption("An interactive conversational assistant powered by LangChain and Gemini.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = "streamlit_session"

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
question = st.chat_input("Ask something...")

if question:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = ask_assistant(
                    question,
                    st.session_state.session_id
                )

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as error:
                st.error(f"Error: {error}")

# Sidebar
with st.sidebar:
    st.header("About")
    st.write("Built using:")
    st.write("- Python")
    st.write("- LangChain")
    st.write("- Google Gemini")
    st.write("- Streamlit")

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.session_state.session_id = "streamlit_session_new"
        st.rerun()