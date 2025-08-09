import streamlit as st
import pandas as pd
from datetime import datetime
import os

st.title("💬 Feedback")

name = st.text_input("Your Name")
email = st.text_input("Email")
rating = st.slider("Rate your experience", 1, 5, 3)
comments = st.text_area("Your Comments or Suggestions")

if st.button("Submit Feedback"):
    if name and email:
        feedback_data = {
            "Name": [name],
            "Email": [email],
            "Rating": [rating],
            "Comments": [comments],
            "Date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
        }

        df = pd.DataFrame(feedback_data)

        if os.path.exists("feedback.csv"):
            df_existing = pd.read_csv("feedback.csv")
            df = pd.concat([df_existing, df], ignore_index=True)

        df.to_csv("feedback.csv", index=False)
        st.success("✅ Thank you for your feedback!")
    else:
        st.warning("Please provide your name and email.")
