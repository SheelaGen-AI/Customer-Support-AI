import streamlit as st


def render_dashboard():

    # -----------------------------------------
    # Session Initialization
    # -----------------------------------------

    if "total_questions" not in st.session_state:
        st.session_state.total_questions = 0

    if "kb_answers" not in st.session_state:
        st.session_state.kb_answers = 0

    if "web_answers" not in st.session_state:
        st.session_state.web_answers = 0

    # -----------------------------------------
    # Dashboard Title
    # -----------------------------------------

    st.markdown(
        """
        <div class="dashboard-title">
            📊 Enterprise Dashboard
        </div>
        """,
        unsafe_allow_html=True
    )

    space1, col1, space2, col2, space3, col3, space4, col4, space5 = st.columns(
    [0.30, 0.90, 0.08, 0.90, 0.08, 0.90, 0.08, 0.90, 0.30],
    gap="small"
)

    with col1:

        st.markdown(
            f"""
            <div class="dashboard-card">
                <div class="dashboard-icon">💬</div>
                <div class="dashboard-value">{st.session_state.total_questions}</div>
                <div class="dashboard-label">Questions</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            f"""
            <div class="dashboard-card">
                <div class="dashboard-icon">📚</div>
                <div class="dashboard-value">{st.session_state.kb_answers}</div>
                <div class="dashboard-label">Knowledge Base</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
            f"""
            <div class="dashboard-card">
                <div class="dashboard-icon">🌐</div>
                <div class="dashboard-value">{st.session_state.web_answers}</div>
                <div class="dashboard-label">Web Search</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:

        st.markdown(
            """
            <div class="dashboard-card">
                <div class="dashboard-icon">🤖</div>
                <div class="dashboard-value">Online</div>
                <div class="dashboard-label">AI Status</div>
            </div>
            """,
            unsafe_allow_html=True
        )