import streamlit as st
from services.chat_handler import ask_assistant
 
 
def render_chat():
    if "chat_open" not in st.session_state:
        st.session_state.chat_open = False
 
    if "messages" not in st.session_state:
        st.session_state.messages = []
 
    # Floating button
    st.markdown(
        """
        <style>
        .chat-toggle {
            position: fixed;
            bottom: 20px;
            right: 20px;
            z-index: 9999;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
 
    if st.button("💬 CPA Application Help", key="chat_toggle"):
        st.session_state.chat_open = not st.session_state.chat_open
 
    if not st.session_state.chat_open:
        return
 
    # Chat window
    st.markdown(
        """
        <style>
        .chat-box {
            position: fixed;
            bottom: 70px;
            right: 20px;
            width: 380px;
            height: 480px;
            background-color: #ffffff;
            border-radius: 12px;
            box-shadow: 0px 4px 20px rgba(0,0,0,0.2);
            padding: 12px;
            z-index: 9999;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
 
    with st.container():
        st.markdown('<div class="chat-box">', unsafe_allow_html=True)
        st.markdown("### 🤖 CPA Application Assistant")
 
        chat_container = st.container()
 
        with chat_container:
            for msg in st.session_state.messages:
                role = msg["role"]
                content = msg["content"]
                if role == "user":
                    st.markdown(f"**You:** {content}")
                else:
                    st.markdown(f"**Assistant:** {content}")
 
        user_input = st.text_input(
            "Ask about CPA applications, renewals, CPE, etc.",
            key="chat_input"
        )
 
        if st.button("Send", key="chat_send") and user_input:
            st.session_state.messages.append(
                {"role": "user", "content": user_input}
            )
 
            response = ask_assistant(user_input)
 
            st.session_state.messages.append(
                {"role": "assistant", "content": response}
            )
 
            st.rerun()
 
        st.markdown("</div>", unsafe_allow_html=True)