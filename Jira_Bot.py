import streamlit as st
import pandas as pd

# Set page title
st.set_page_config(page_title="OpenJiraBot - Jira Chatbot Portal", layout="wide")

st.title("🧠 OpenJiraBot - Jira Chatbot Portal")
st.markdown("Upload your Jira export CSV or Excel file and explore your ticket data!")

# File uploader
uploaded_file = st.file_uploader("📂 Upload Jira CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file:
    try:
        # Load the file into a DataFrame
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success(f"✅ File '{uploaded_file.name}' uploaded successfully!")

        # Show a preview of the uploaded data
        st.subheader("Preview of your Jira tickets:")
        st.dataframe(df.head(5))  # Show first 5 rows

        # Optionally, show basic stats
        st.subheader("Basic Information")
        st.write(f"Total tickets: {len(df)}")
        st.write(f"Columns detected: {', '.join(df.columns)}")

    except Exception as e:
        st.error(f"❌ Error reading file: {e}")

streamlit
pandas
openpyxl
