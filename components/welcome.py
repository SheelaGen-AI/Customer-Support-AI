import os
import streamlit as st


def render_welcome():

    left, right = st.columns([2.8, 1], gap="medium")

    # -----------------------------------------------------
    # Welcome Section
    # -----------------------------------------------------

    with left:

        with st.container(border=True):

            st.markdown("## 👋 Welcome to Sheela Technology Private Limited")

            st.markdown("**Enterprise AI Customer Support Portal**")

            st.write(
                "Our AI Assistant is available **24×7** to answer your "
                "customer queries instantly using our **Knowledge Base**, "
                "**CrewAI Agents**, **RAG Pipeline**, and **Live Web Search**."
            )

    # -----------------------------------------------------
    # Robot Image
    # -----------------------------------------------------

    with right:

        with st.container(border=True):

            if os.path.exists("assets/robot.png"):

                st.image(
                    "assets/robot.png",
                    width="stretch"
                )