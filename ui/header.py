import streamlit as st
 
def render_header():
    col1, col2, col3, col4 = st.columns([4, 1, 1, 1])
 
    with col1:
        st.markdown("## 📊 CPA Agentic Application Portal")
 
    with col2:
        if st.button("🏠 Home"):
            st.session_state["page"] = "home"
 
    with col3:
        if st.button("📝 Applications"):
            st.session_state["page"] = "applications"
 
    with col4:
        if st.button("❓ Help"):
            st.session_state["page"] = "help"