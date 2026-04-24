import streamlit as st
import sys
import os

# Fix path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

st.title("🤖 Enterprise RAG Chatbot")

# Try importing chatbot safely
try:
    from chatbot.chatbot import generate_answer
    st.success("✅ Chatbot loaded successfully")
except Exception as e:
    st.error(f"❌ Chatbot import failed: {e}")
    st.stop()

# UI
role = st.selectbox("Select Role", ["HR", "Finance", "Marketing", "CEO"])
query = st.text_input("Ask your question")

if st.button("Submit"):
    if query:
        with st.spinner("Thinking... 🤔"):
            try:
                answer = generate_answer(query, role)
                st.success(answer)
            except Exception as e:
                st.error(f"Error while generating answer: {e}")
    else:
        st.warning("Please enter a question")



