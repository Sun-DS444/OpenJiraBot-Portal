from Controller.MainController import csvProcessController,ChatProcess
import streamlit as st
from Portal.page_css import provide_animated_css
from Portal.theme import THEME_COLORS
from DALayer.TableCreation import dbCreation

def main():
    db=dbCreation()
    db.TableCreation()

    # ------------------------------------------------
    # PAGE CONFIG
    # ------------------------------------------------
    st.set_page_config(page_title="OpenJiraBot", page_icon="⚡", layout="wide")

    # ------------------------------------------------
    # SESSION DEFAULTS
    # ------------------------------------------------
    if "theme" not in st.session_state:
        st.session_state.theme = "Dark Blue"


    st.sidebar.markdown("### Theme")

    col1, col2 = st.sidebar.columns(2)
    if col1.button("🔵", help="Dark Blue Theme"):
        st.session_state.theme = "Dark Blue"
    if col2.button("⚫", help="Dark Black Theme"):
        st.session_state.theme = "Dark Black"

    st.sidebar.markdown("### 📂 Upload Jira CSV/Excel (Admin Only)")
    # theme = st.session_state.theme
    # colors = THEME_COLORS[theme]
    # bg = colors["bg"]
    # fg = colors["fg"]
    # accent = colors["accent"]
    # sidebar_bg = colors["sidebar"]

    _animated_css=provide_animated_css(st)
    st.markdown(_animated_css, unsafe_allow_html=True)
    uploaded_file = st.sidebar.file_uploader("", type=["csv", "xlsx"], label_visibility="collapsed")
    if uploaded_file:
        csvProcessController(st,uploaded_file)
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"**You:** {msg['content']}")
        else:
            st.markdown(f"**Assistant:** {msg['content']}")

    with st.form(key="input_form", clear_on_submit=True):
        user_input = st.text_input("Ask me about Jira tickets or type a question...", max_chars=1000)
        send = st.form_submit_button("Send")

    if send and user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        # st.experimental_return()
        st.rerun()
    ChatProcess(st)
    st.markdown("<div style='height:40px'></div>", unsafe_allow_html=True)



if __name__ == "__main__":
    main()
