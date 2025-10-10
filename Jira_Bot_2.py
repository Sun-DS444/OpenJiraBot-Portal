# File: OpenJiraBot.py

import streamlit as st
import pandas as pd
import psycopg2
from sentence_transformers import SentenceTransformer
import numpy as np
from psycopg2.extras import execute_values

# ----------------------------
# PostgreSQL connection config
# ----------------------------
DB_HOST = "ep-bitter-brook-adky0jvt-pooler.c-2.us-east-1.aws.neon.tech"
DB_PORT = "5432"
DB_NAME = "Data science"
DB_USER = "neondb_owner"
DB_PASSWORD = "npg_CfIcFp7dV6eb"

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        sslmode="require"
    )

# ----------------------------
# Initialize embedding model
# ----------------------------
st.info("Loading embedding model (all-mpnet-base-v2)...")
model = SentenceTransformer('all-mpnet-base-v2')  # upgraded for better accuracy

# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(page_title="OpenJiraBot", layout="wide")
st.title("🧠 OpenJiraBot - Semantic Jira Chatbot Portal")

# ----------------------------
# File upload
# ----------------------------
uploaded_file = st.file_uploader("Upload Jira CSV/Excel", type=["csv", "xlsx"])
if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success(f"Loaded {len(df)} tickets!")

    # Validate required columns
    required_cols = ["TicketID", "Title", "Description"]
    if not all(col in df.columns for col in required_cols):
        st.error(f"CSV missing required columns: {required_cols}")
    else:
        st.info("Generating embeddings for tickets...")
        text_data = (df['Title'] + " " + df['Description']).tolist()
        embeddings = model.encode(text_data, show_progress_bar=True)
        st.success("Embeddings generated!")

        # ----------------------------
        # Store tickets & embeddings in PostgreSQL
        # ----------------------------
        conn = get_connection()
        cur = conn.cursor()

        # Enable pgvector extension
        cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")

        # Create table if not exists
        cur.execute("""
            CREATE TABLE IF NOT EXISTS jira_tickets (
                ticketid TEXT PRIMARY KEY,
                title TEXT,
                description TEXT,
                embedding VECTOR(768)
            );
        """)
        conn.commit()

        # Insert tickets
        records = [
            (str(row['TicketID']), row['Title'], row['Description'], embeddings[i].tolist())
            for i, row in df.iterrows()
        ]
        execute_values(cur,
                       "INSERT INTO jira_tickets (ticketid, title, description, embedding) VALUES %s "
                       "ON CONFLICT (ticketid) DO UPDATE SET title=EXCLUDED.title, description=EXCLUDED.description, embedding=EXCLUDED.embedding;",
                       records)
        conn.commit()
        cur.close()
        conn.close()
        st.success(f"Saved {len(df)} tickets + embeddings to PostgreSQL!")

# ----------------------------
# Semantic search
# ----------------------------
st.header("🔎 Search similar tickets")
query = st.text_input("Enter your Jira query")
top_k = st.slider("Number of similar tickets to retrieve", 1, 10, 5)

if query:
    conn = get_connection()
    cur = conn.cursor()

    query_embedding = model.encode([query])[0].tolist()

    cur.execute(f"""
        SELECT ticketid, title, description
        FROM jira_tickets
        ORDER BY embedding <-> %s
        LIMIT %s;
    """, (query_embedding, top_k))

    results = cur.fetchall()
    cur.close()
    conn.close()

    if results:
        st.success(f"Found {len(results)} similar tickets:")
        for ticketid, title, desc in results:
            st.markdown(f"**{ticketid} | {title}**  \n{desc}")
    else:
        st.warning("No similar tickets found!")
