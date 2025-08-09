import streamlit as st

st.set_page_config(page_title="Shiksha Translator", layout="centered")

# Create two columns: left for text, right for image
col1, col2 = st.columns([3, 1])  # ratio 3:1 for spacing

with col1:
    st.title("🌏 Shiksha Translator")
    st.write("Welcome to Shiksha Translator — an innovative platform dedicated to bridging the language gap in education. In a diverse country where students speak different regional languages, access to quality learning materials can often be limited by language barriers. Shiksha Translator empowers learners, teachers, and institutions by providing seamless, accurate translations of educational content into multiple Indian languages. ")

with col2:
    st.image("https://png.pngtree.com/png-vector/20220724/ourmid/pngtree-colorful-education-logo-design-vector-png-image_6040349.png", width=200)

st.markdown("""
### 📌 What you can do here:
- **Translate Text** — Instantly translate between multiple languages.
- **Translate Files** — Upload `.txt` documents for translation.
- **Feedback** — Share your thoughts and suggestions.
- **About** — Learn more about this project.

💡 Use the sidebar to navigate between pages.
""")

st.success("Start translating now by selecting a page from the sidebar!")
