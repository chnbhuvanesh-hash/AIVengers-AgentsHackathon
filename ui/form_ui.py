import streamlit as st
import urllib.parse
 
APPLICATIONS = {
    "CPA License Application (New)": "cpa_new",
    "CPA License Renewal": "cpa_renewal",
    "State Transfer / Mobility Application": "state_transfer",
    "CPE Credit Reporting": "cpe_reporting",
    "Ethics Exam Completion": "ethics_exam",
    "Firm Registration": "firm_registration",
    "Name / Address Change": "profile_update",
    "License Reinstatement": "license_reinstatement"
}
 
# -----------------------------
# APPLICATION LIST (NEW TAB)
# -----------------------------
def render_application_links():
    for label, key in APPLICATIONS.items():
        url_key = urllib.parse.quote(key)
        st.markdown(
            f"""
            🔗 <a href="/?form={url_key}" target="_blank">
                <strong>{label}</strong>
            </a>
            """,
            unsafe_allow_html=True
        )
 
# -----------------------------
# INDIVIDUAL FORM PAGE
# -----------------------------
def render_application_form(form_key):
    reverse_map = {v: k for k, v in APPLICATIONS.items()}
    form_title = reverse_map.get(form_key, "CPA Application")
 
    st.markdown(f"## 📄 {form_title}")
    st.info("Please complete the form below and submit.")
 
    with st.form(key=form_key):
        col1, col2 = st.columns(2)
 
        with col1:
            full_name = st.text_input("Full Name *")
            email = st.text_input("Email *")
            state = st.selectbox(
                "State",
                ["California", "Texas", "New York"]
            )
 
        with col2:
            license_number = st.text_input("License Number (if applicable)")
            effective_date = st.date_input("Effective Date")
 
        additional_info = st.text_area("Additional Information")
 
        submitted = st.form_submit_button("Submit")
 
        if submitted:
            st.success("✅ Application submitted successfully!")