import streamlit as st
from deep_translator import GoogleTranslator
from languages import LANGUAGES

st.title("📝 Text Translator")

text = st.text_area("Enter text to translate")

source = st.selectbox("Source Language", LANGUAGES.keys(), format_func=lambda x: LANGUAGES[x])
target = st.selectbox("Target Language", LANGUAGES.keys(), format_func=lambda x: LANGUAGES[x])

if st.button("Translate"):
    if text.strip():
        translated = GoogleTranslator(source=source, target=target).translate(text)
        st.success(f"**Translated Text:** {translated}")
    else:
        st.warning("Please enter text first.")
