from datetime import datetime
import streamlit as st


def render_header():

    current_time = datetime.now().strftime("%d %b %Y | %I:%M %p")

    left, middle, right = st.columns([7, 1.6, 1.8], gap="medium")

    with left:

        st.markdown(
            """
            <div class="header-title">
                <h1>🤖 AI Customer Support Portal</h1>
                <p>Enterprise AI Assistant powered by CrewAI</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with middle:

        st.success("🟢 Online")

    with right:

        st.info(f"🕒 {current_time}")

    st.markdown("<hr>", unsafe_allow_html=True)