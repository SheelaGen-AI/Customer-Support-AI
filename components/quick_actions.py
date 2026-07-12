import streamlit as st


def render_quick_actions():

    st.markdown("## ⚡ Quick Actions")

    st.markdown("<br>", unsafe_allow_html=True)

    # =====================================================
    # ROW 1
    # =====================================================

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:

     if st.button(
      "📦\n\nTrack Order",
       width="stretch",
       key="track_order"
    ):

       st.session_state.quick_question = "__SHOW_TRACK_ORDER__"

       st.rerun()

    with col2:

        if st.button(
            "💰\nRefund Policy",
            width="stretch",
            key="refund_policy",
        ):

            st.session_state.quick_question = "__SHOW_REFUND__"

            st.rerun()

    with col3:

        if st.button(
            "🚚\nShipping",
            width="stretch",
            key="shipping",
        ):

            st.session_state.quick_question = "__SHOW_SHIPPING__"

            st.rerun()

    st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

    # =====================================================
    # ROW 2
    # =====================================================

    col4, col5, col6 = st.columns(3, gap="medium")

    with col4:

        if st.button(
          "📞\n\nContact Support",
           width="stretch",
           key="contact_support"
        ):

         st.session_state.quick_question = "__SHOW_CONTACT__"

         st.rerun()

    with col5:

        if st.button(
            "❓\nFAQ",
            width="stretch",
            key="faq",
        ):

            st.session_state.quick_question = "__SHOW_FAQ__"

            st.rerun()

    with col6:

        if st.button(
          "📧\n\nEmail Support",
          width="stretch",
          key="email_support"
        ):

          st.session_state.quick_question = "__SHOW_EMAIL__"

          st.rerun()