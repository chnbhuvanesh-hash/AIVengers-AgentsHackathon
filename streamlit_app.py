import streamlit as st
from services.chat_handler import ask_assistant
 
# -------------------------------------------------
# Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="CPA Agentic Application Portal",
    layout="wide",
    initial_sidebar_state="collapsed",
)
 
# -------------------------------------------------
# Global Styles (Light Red Theme + Banner)
# -------------------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #fff1f2;
    }
 
    .header {
        background: linear-gradient(90deg, #fecaca, #fde68a);
        padding: 28px;
        border-radius: 16px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
    }
 
    .forms-container a {
        display: block;
        padding: 10px 0;
        font-size: 16px;
        font-weight: 500;
        text-decoration: none;
    }
 
    .forms-container a:hover {
        text-decoration: underline;
    }
 
    </style>
    """,
    unsafe_allow_html=True,
)
 
# -------------------------------------------------
# Header Banner
# -------------------------------------------------
st.markdown(
    """
    <div class="header">
        <h1>📊 CPA Agentic Application Portal</h1>
        <p>
            Apply for CPA services and get instant guidance powered by Confluence knowledge
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
 
# -------------------------------------------------
# CPA Application Forms (Preferred Version)
# -------------------------------------------------
st.subheader("📄 CPA Application Forms")
st.caption("Click an application to open it in a new tab.")
 
st.markdown(
    """
    <div class="forms-container">
        🔗 <a href="https://example.com/license-application" target="_blank">CPA License Application (New)</a>
        🔗 <a href="https://example.com/license-renewal" target="_blank">CPA License Renewal</a>
        🔗 <a href="https://example.com/state-transfer" target="_blank">State Transfer / Mobility Application</a>
        🔗 <a href="https://example.com/cpe-reporting" target="_blank">CPE Credit Reporting</a>
        🔗 <a href="https://example.com/ethics-exam" target="_blank">Ethics Exam Completion</a>
        🔗 <a href="https://example.com/firm-registration" target="_blank">Firm Registration</a>
        🔗 <a href="https://example.com/address-change" target="_blank">Name / Address Change</a>
        🔗 <a href="https://example.com/license-reinstatement" target="_blank">License Reinstatement</a>
    </div>
    """,
    unsafe_allow_html=True,
)
 
# -------------------------------------------------
# Chat State Initialization
# -------------------------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
 
# -------------------------------------------------
# Embedded Chat Assistant (Production Grade)
# -------------------------------------------------
st.markdown("---")
st.markdown("### 💬 CPA Application Help Assistant")
 
# Render conversation
for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(message)
 
# Chat input (Enter to send)
user_prompt = st.chat_input("Ask anything about CPA applications, renewals, CPE, or state rules...")
 
if user_prompt:
    # Show user message
    st.session_state.chat_history.append(("user", user_prompt))
    with st.chat_message("user"):
        st.markdown(user_prompt)
 
    # Assistant response
    with st.chat_message("assistant"):
        with st.spinner("Searching Confluence knowledge..."):
            response = ask_assistant(
                user_prompt,
                st.session_state.chat_history
            )
            st.markdown(response)
 
    st.session_state.chat_history.append(("assistant", response))