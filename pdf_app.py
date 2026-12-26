
import streamlit as st
import pymupdf as fitz

st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📚"
)

st.title("📚 AI StudyMate")
st.write("Upload your PDF and extract its text.")

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("PDF uploaded successfully!")

    pdf_bytes = uploaded_file.getvalue()

    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    st.write("Total Pages:", len(document))

    for page_number, page in enumerate(document, start=1):

        text = page.get_text()

        st.subheader(f"Page {page_number}")

        st.text_area(
            f"Extracted Text - Page {page_number}",
            text,
            height=200
        )
