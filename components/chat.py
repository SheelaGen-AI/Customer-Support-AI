import streamlit as st
from datetime import datetime

from crew.customer_support_crew import run_customer_support


def current_time():
    """Return current time for chat messages."""
    return datetime.now().strftime("%I:%M %p")


def initialize_chat():
    """Initialize session state."""

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "quick_question" not in st.session_state:
        st.session_state.quick_question = None


def add_message(role, content):
    """Store chat history."""

    st.session_state.messages.append(
        {
            "role": role,
            "content": content,
            "time": current_time()
        }
    )


def process_question(question):
    """Send question to CrewAI and display response."""

    add_message("user", question)

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is thinking..."):

            try:

                response = run_customer_support(question)

            except Exception as e:

                response = f"❌ Error : {e}"

        st.markdown(response)

    add_message("assistant", response)


def render_chat():

    initialize_chat()

    st.subheader("💬 AI Customer Support")

    col1, col2 = st.columns([8,2])

    with col2:

        if st.button(
            "🗑 Clear Chat",
            use_container_width=True
        ):

            st.session_state.messages = []

            st.rerun()

    st.divider()

    # -----------------------------
    # Display Previous Messages
    # -----------------------------

    for msg in st.session_state.messages:

        with st.chat_message(msg["role"]):

            st.markdown(msg["content"])

            st.caption(msg["time"])

    # -----------------------------
    # Handle Quick Action
    # -----------------------------

    if st.session_state.quick_question:

        question = st.session_state.quick_question

        st.session_state.quick_question = None

        process_question(question)

    # -----------------------------
    # Chat Input
    # -----------------------------

    prompt = st.chat_input(
        "Ask anything about our products or services..."
    )

    if prompt:

        process_question(prompt)