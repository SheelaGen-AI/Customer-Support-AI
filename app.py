import streamlit as st

from components.header import render_header
from components.sidebar import render_sidebar
from components.welcome import render_welcome
from components.quick_actions import render_quick_actions
from components.chat_ui import render_chat
from components.dashboard import render_dashboard


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="AI Customer Support Portal",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# LOAD CSS
# ==========================================================

try:

    with open("styles/style.css", encoding="utf-8") as css:

        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True
        )

except FileNotFoundError:

    pass

# ==========================================================
# SESSION STATE
# ==========================================================

# Chat Messages

if "messages" not in st.session_state:

    st.session_state.messages = []


# Quick Action Button

if "quick_question" not in st.session_state:

    st.session_state.quick_question = None


# Dashboard Statistics

if "total_questions" not in st.session_state:

    st.session_state.total_questions = 0


if "kb_answers" not in st.session_state:

    st.session_state.kb_answers = 0


if "web_answers" not in st.session_state:

    st.session_state.web_answers = 0


# Session Start Time

if "session_start" not in st.session_state:

    from datetime import datetime

    st.session_state.session_start = datetime.now()


# Chat History

if "show_history" not in st.session_state:

    st.session_state.show_history = False

# ==========================================================
# DASHBOARD SESSION STATE
# ==========================================================

if "total_questions" not in st.session_state:

    st.session_state.total_questions = 0

if "kb_answers" not in st.session_state:

    st.session_state.kb_answers = 0

if "web_answers" not in st.session_state:

    st.session_state.web_answers = 0

if "session_start" not in st.session_state:

    from datetime import datetime

    st.session_state.session_start = datetime.now()    

# ==========================================================
# PAGE
# ==========================================================

render_sidebar()

render_header()

render_dashboard()

render_welcome()

render_quick_actions()

render_chat()

