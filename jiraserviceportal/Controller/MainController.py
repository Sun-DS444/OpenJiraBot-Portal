import streamlit as st
from Portal.theme import THEME_COLORS
from Service.Csv_process import process_csv
from sentence_transformers import SentenceTransformer
from DALayer.DbAction import get_data
import pandas as pd

def csvProcessController(_st:st,uploaded_file):

    

    with st.spinner("Loading AI model..."):
        model = SentenceTransformer('all-MiniLM-L6-v2')
    _process_csv,e=process_csv(uploaded_file,model)

    if _process_csv:
        _st.sidebar.success("✅ Data stored successfully!")
    else:
        _st.sidebar.error(f"Upload error:{e}")
    _st.markdown('<h1>💬 OpenJiraBot Assistant</h1>', unsafe_allow_html=True)
    _st.write("What’s on the radar today, Buddy?")
    _st.markdown("---")

def ChatProcess(_st:st):
    if _st.session_state.messages and _st.session_state.messages[-1]["role"] == "user":
        prompt = _st.session_state.messages[-1]["content"]
        try:
            
            with st.spinner("Loading AI model..."):
                model = SentenceTransformer('all-MiniLM-L6-v2')
            query_embedding = model.encode([prompt])[0]
            vector_str = "[" + ",".join(map(str, query_embedding.tolist())) + "]"
            results = get_data(vector_str)
            

            if results:
                df_display = pd.DataFrame(results, columns=["TicketID", "Title", "Description", "Status"])
                df_display["Description"] = df_display["Description"].astype(str).str.slice(0, 180) + "..."
                _st.session_state.messages.append({"role": "assistant", "content": "Here are similar Jira tickets found."})
                _st.markdown("**Assistant:** Here are similar Jira tickets found.")
                _st.dataframe(df_display, use_container_width=True)
            else:
                _st.session_state.messages.append({"role": "assistant", "content": "No related Jira tickets found."})
                _st.markdown("**Assistant:** No related Jira tickets found.")
        except Exception as e:
            _st.error(e)