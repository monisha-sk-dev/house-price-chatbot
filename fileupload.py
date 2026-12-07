import streamlit as st

def upload_file():
    uploaded_file = st.file_uploader(
        "Upload your document",
        type=["csv"],
        accept_multiple_files=True

    )

    return uploaded_file