import os
from datetime import datetime

import streamlit as st

from crew.customer_support_crew import run_customer_support


# ==========================================================
# CURRENT TIME
# ==========================================================

def current_time():

    return datetime.now().strftime("%I:%M %p")


# ==========================================================
# SESSION INITIALIZATION
# ==========================================================

def initialize_chat():

    if "messages" not in st.session_state:

        st.session_state.messages = []

    if "quick_question" not in st.session_state:

        st.session_state.quick_question = None


# ==========================================================
# ADD MESSAGE
# ==========================================================

def add_message(role, content):

    st.session_state.messages.append(
        {
            "role": role,
            "content": content,
            "time": current_time()
        }
    )


# ==========================================================
# READ KNOWLEDGE BASE DOCUMENT
# ==========================================================

def read_document(filename):

    filepath = os.path.join(
        "knowledge_base",
        "company_documents",
        filename
    )

    if not os.path.exists(filepath):

        return f"❌ {filename} not found."

    try:

        with open(
            filepath,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()

    except Exception as e:

        return f"❌ Unable to read {filename}\n\n{str(e)}"


# ==========================================================
# PROCESS QUESTION
# ==========================================================

def process_question(question):
     # ------------------------------------------------------
    # Update Dashboard Statistics
    # ------------------------------------------------------

    st.session_state.total_questions += 1

    # ---------------------------------------------
    # FAQ
    # ---------------------------------------------

    if question == "__SHOW_FAQ__":

        add_message(
            "user",
            "Show me the Frequently Asked Questions."
        )

        answer = read_document(
            "FAQs.txt"
        )

        add_message(
            "assistant",
            answer
        )
        st.session_state.kb_answers += 1
        return

    # ---------------------------------------------
    # REFUND POLICY
    # ---------------------------------------------

    if question == "__SHOW_REFUND__":

        add_message(
            "user",
            "Show me the Refund Policy."
        )

        answer = read_document(
            "Return_Policy.txt"
        )

        add_message(
            "assistant",
            answer
        )
        st.session_state.kb_answers += 1 
        return

    # ---------------------------------------------
    # SHIPPING POLICY
    # ---------------------------------------------

    if question == "__SHOW_SHIPPING__":

        add_message(
            "user",
            "Show me the Shipping Policy."
        )

        answer = read_document(
            "Shipping_Policy.txt"
        )

        add_message(
            "assistant",
            answer
        )
        st.session_state.kb_answers += 1 
        return

    # ---------------------------------------------
    # WARRANTY POLICY
    # ---------------------------------------------

    if question == "__SHOW_WARRANTY__":

        add_message(
            "user",
            "Show me the Warranty Policy."
        )

        answer = read_document(
            "Warranty_Policy.txt"
        )

        add_message(
            "assistant",
            answer
        )
        st.session_state.kb_answers += 1
        return

    # ---------------------------------------------
    # PRODUCT CATALOG
    # ---------------------------------------------

    if question == "__SHOW_PRODUCTS__":

        add_message(
            "user",
            "Show me the Product Catalog."
        )

        answer = read_document(
            "Product_Catalog.txt"
        )

        add_message(
            "assistant",
            answer
        )
        st.session_state.kb_answers += 1
        return
    # ---------------------------------------------
    # TRACK ORDER
    # ---------------------------------------------

    if question == "__SHOW_TRACK_ORDER__":

        add_message(
           "user",
           "Show me the Order Tracking Information."
        )

        answer = read_document(
            "Track_Order.txt"
        )

        add_message(
           "assistant",
            answer
        )
        st.session_state.kb_answers += 1
        return
    # ---------------------------------------------
    # CONTACT SUPPORT
    # ---------------------------------------------

    if question == "__SHOW_CONTACT__":

       add_message(
        "user",
        "Show me the Contact Support Information."
        )

       answer = read_document(
         "Contact_Support.txt"
       )

       add_message(
        "assistant",
         answer
       )
       st.session_state.kb_answers += 1   
       return
    
    # ---------------------------------------------
    # EMAIL SUPPORT
    # ---------------------------------------------

    if question == "__SHOW_EMAIL__":

       add_message(
        "user",
        "Show me the Email Support Information."
        )

       answer = read_document(
         "Contact_Support.txt"
        )

       add_message(
           "assistant",
           answer
        )
       st.session_state.kb_answers += 1
       return

    # ---------------------------------------------
    # NORMAL CREWAI FLOW
    # ---------------------------------------------

    add_message(
        "user",
        question
    )

    with st.spinner(
        "🤖 AI Assistant is preparing your response..."
    ):

        try:

            answer = run_customer_support(question)
            # Count Web Search if KB could not answer

            answer_text = str(answer)

            if "Knowledge Base Result" not in answer_text:
             st.session_state.web_answers += 1

            # Show only the final response

            if hasattr(answer, "raw"):

                answer = answer.raw

            elif isinstance(answer, dict):

                answer = answer.get("raw", str(answer))

            else:

                answer = str(answer)

        except Exception as e:

            answer = f"❌ {str(e)}"

    add_message(
        "assistant",
        answer
    )

# ==========================================================
# RENDER CHAT
# ==========================================================

def render_chat():

    initialize_chat()

    # ------------------------------------------------------
    # Chat Header
    # ------------------------------------------------------

    left, right = st.columns([8, 2])

    with left:
        st.subheader("🤖 AI Assistant")

    with right:

        if st.button(
            "🗑 Clear Chat",
            width="stretch",
            key="clear_chat"
        ):

            st.session_state.messages = []
            st.rerun()

    st.divider()

    # ------------------------------------------------------
    # Welcome Card
    # ------------------------------------------------------

    if len(st.session_state.messages) == 0:

        st.info(
            """
👋 **Hello!**

Welcome to **Sheela Technology Private Limited**.

I'm your Enterprise AI Customer Support Assistant.

Please type your question below or use one of the Quick Action buttons above.
"""
        )

    # ------------------------------------------------------
    # CHAT HISTORY VIEW
    # ------------------------------------------------------

    if st.session_state.show_history:

     st.markdown("## 🕘 Chat History")

     if len(st.session_state.messages) == 0:

        st.info("No chat history available.")

     else:

        for message in st.session_state.messages:

            if message["role"] == "user":

                st.markdown(
                    f"""
**👤 Customer**

{message["content"]}

🕒 {message["time"]}

---
"""
                )

            else:

                st.markdown(
                    f"""
**🤖 AI Assistant**

{message["content"]}

🕒 {message["time"]}

---
"""
                )

    if st.button(
        "⬅ Back to Chat",
        key="back_to_chat"
      ):

        st.session_state.show_history = False

        st.rerun()

    else:

    # ------------------------------------------------------
    # NORMAL CHAT VIEW
    # ------------------------------------------------------

     for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.write(message["content"])

            st.caption(message["time"])

    # ------------------------------------------------------
    # Quick Action Processing
    # ------------------------------------------------------

    if st.session_state.quick_question is not None:

        question = st.session_state.quick_question

        st.session_state.quick_question = None

        process_question(question)

        st.rerun()

   # ==========================================================
   # CHAT WINDOW
   # ==========================================================

    st.markdown(
        """
        <div class="chat-window-title">
            💬 Chat Window
        </div>
        """,
        unsafe_allow_html=True
    )

    question = st.chat_input(
        "Ask anything about our products or services..."
    )

    if question:

        process_question(question)

        st.rerun()