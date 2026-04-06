import streamlit as st
from model import suggest_code
from utils import highlight_matches

st.set_page_config(page_title="AI Autocomplete", layout="wide")

# Header
st.title("💻 AI Code Autocompleter (Offline)")
st.caption("Built with Streamlit + NumPy + Pandas")

# Sidebar
st.sidebar.header("⚙️ Settings")
language = st.sidebar.selectbox("Language", ["Python", "Pandas", "NumPy"])
top_k = st.sidebar.slider("Suggestions", 1, 5, 3)

# Input
code_input = st.text_area("Write your code:", height=200)

if st.button("🔍 Suggest"):
    if code_input.strip() == "":
        st.warning("Enter some code")
    else:
        suggestions = suggest_code(code_input, language, top_k)

        st.subheader("✨ Suggestions")

        for i, s in enumerate(suggestions):
            st.code(s, language="python")