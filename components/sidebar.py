import os
import pandas as pd
import streamlit as st

from google_sheet_reader import read_google_sheet


def render_sidebar():

    with st.sidebar:

        # ==========================================================
        # COMPANY LOGO
        # ==========================================================

        if os.path.exists("assets/company.png"):

            st.image(
                "assets/company.png",
                width=190
            )

        st.markdown(
            """
<div style="text-align:center;">

<h2 style="
margin-top:5px;
margin-bottom:2px;
color:white;
font-weight:700;
">
Sheela Technology
</h2>

<p style="
margin-top:0;
color:#D8E6FF;
font-size:18px;
">
Private Limited
</p>

</div>
""",
            unsafe_allow_html=True
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # ==========================================================
        # NAVIGATION
        # ==========================================================

        st.caption("NAVIGATION")

        st.button(
            "🏠 Home",
            use_container_width=True,
            key="home_btn"
        )

        # ==========================================================
        # NEW CHAT
        # ==========================================================

        if st.button(
            "💬 New Chat",
            use_container_width=True,
            key="new_chat_btn"
        ):

            st.session_state["messages"] = []

            st.session_state["quick_question"] = None

            st.session_state["total_questions"] = 0

            st.session_state["kb_answers"] = 0

            st.session_state["web_answers"] = 0

            st.session_state["show_history"] = False

            st.rerun()

        # ==========================================================
        # CHAT HISTORY
        # ==========================================================

        if st.button(
            "🕘 Chat History",
            use_container_width=True,
            key="history_btn"
        ):

            st.session_state["show_history"] = True

            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)

        # ==========================================================
        # DOWNLOADS
        # ==========================================================

        st.caption("DOWNLOADS")

        logs = read_google_sheet()

        if len(logs) == 0:

            st.button(
                "⬇ Download Customer Logs",
                use_container_width=True,
                disabled=True,
                key="download_btn"
            )

        else:

            df = pd.DataFrame(
                logs,
                columns=[
                    "Timestamp",
                    "Customer Question",
                    "Final Answer",
                    "Source",
                    "RAG Used",
                    "Web Search Used"
                ]
            )

            csv = df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="⬇ Download Customer Logs",
                data=csv,
                file_name="Customer_Support_Logs.csv",
                mime="text/csv",
                use_container_width=True,
                key="download_btn"
            )

        st.markdown("<br>", unsafe_allow_html=True)

        # ==========================================================
        # SYSTEM STATUS
        # ==========================================================

        st.caption("SYSTEM STATUS")

        st.success("🟢 All Systems Operational")

        systems = [

            ("CrewAI", "Online"),

            ("RAG Knowledge Base", "Online"),

            ("Web Search", "Online"),

            ("Google Sheets", "Online")

        ]

        for service, status in systems:

            left, right = st.columns([3, 2])

            with left:

                st.write(f"✅ {service}")

            with right:

                st.markdown(
                    f"""
<div style="
text-align:right;
color:#22C55E;
font-weight:600;
">
{status}
</div>
""",
                    unsafe_allow_html=True
                )

        st.markdown("<br>", unsafe_allow_html=True)

        # ==========================================================
        # FOOTER
        # ==========================================================

        st.markdown(
            """
<hr>

<div style="
text-align:center;
color:#C7D7F5;
font-size:13px;
line-height:1.8;
">

<b>Enterprise AI Portal</b><br>

Version 2.0

</div>
""",
            unsafe_allow_html=True
        )