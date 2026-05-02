import streamlit as st
from parser import extract_text
from auditor import detect_drift

# Page configuration
st.set_page_config(
    page_title="Hati AI",
    page_icon="🛡️",
    layout="wide"
)

# Header
st.title("🛡️ Hati AI")
st.subheader("Autonomous Technical Drift Detection Platform")

st.markdown("---")

# File upload section
col1, col2 = st.columns(2)

with col1:

    spec_file = st.file_uploader(
        "Upload Target Specification",
        type=["txt", "pdf", "docx"]
    )

with col2:

    impl_file = st.file_uploader(
        "Upload Implementation File",
        type=["txt", "pdf", "docx"]
    )

# Run audit
if spec_file and impl_file:

    st.success("Files uploaded successfully!")

    # Extract text
    spec_text = extract_text(spec_file)
    impl_text = extract_text(impl_file)

    # Run audit engine
    findings = detect_drift(spec_text, impl_text)

    st.markdown("---")

    st.subheader("📋 Audit Findings")

    # Findings exist
    if findings:

        for finding in findings:

            with st.container():

                st.markdown("---")

                st.subheader(f"🚨 {finding['issue']}")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Severity",
                    finding['severity']
                )

                col2.metric(
                    "Compliance",
                    finding['compliance']
                )

                col3.metric(
                    "Status",
                    finding['status']
                )

                st.warning(
                    "Technical drift detected between specification and implementation."
                )

    # No findings
    else:

        st.success("✅ No technical drift detected.")