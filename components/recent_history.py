import streamlit as st

from google_sheet_reader import read_recent_history


def render_recent_history():

    st.markdown("### 📜 Recent Conversations")

    try:

        history = read_recent_history(limit=10)

        if len(history) == 0:

            st.info("No conversations available.")

            return

        for row in history:

            try:

                timestamp = row[0]

                question = row[1]

            except IndexError:

                continue

            with st.container():

                st.caption(timestamp)

                st.write(f"💬 {question}")

                st.divider()

    except Exception as e:

        st.error(f"Unable to load chat history.\n\n{e}")