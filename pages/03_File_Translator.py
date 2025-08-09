import streamlit as st
from deep_translator import GoogleTranslator
from languages import LANGUAGES
from docx import Document
from pdfminer.high_level import extract_text
import io

st.title("📄 File Translator")

uploaded_file = st.file_uploader("Upload a file", type=["txt", "pdf", "docx"])

source = st.selectbox("Source Language", LANGUAGES.keys(), format_func=lambda x: LANGUAGES[x])
target = st.selectbox("Target Language", LANGUAGES.keys(), format_func=lambda x: LANGUAGES[x])

def read_txt(file_bytes):
    return file_bytes.decode("utf-8")

def read_docx(file_bytes):
    doc = Document(io.BytesIO(file_bytes))
    return "\n".join([para.text for para in doc.paragraphs])

def read_pdf(file_bytes):
    with io.BytesIO(file_bytes) as fh:
        return extract_text(fh)

if uploaded_file is not None:
    file_bytes = uploaded_file.read()

    # Detect file type
    if uploaded_file.name.endswith(".txt"):
        text = read_txt(file_bytes)
    elif uploaded_file.name.endswith(".docx"):
        text = read_docx(file_bytes)
    elif uploaded_file.name.endswith(".pdf"):
        text = read_pdf(file_bytes)
    else:
        st.error("Unsupported file type.")
        st.stop()

    st.text_area("Original Text", text, height=200)

    if st.button("Translate File"):
        translated = GoogleTranslator(source=source, target=target).translate(text)
        st.text_area("Translated Text", translated, height=200)

        st.download_button("Download Translated File",
                           data=translated,
                           file_name="translated.txt",
                           mime="text/plain")

