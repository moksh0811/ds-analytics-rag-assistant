import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from main import run_rag_pipeline

# Page config
st.set_page_config(
    page_title="DS AI Assistant",
    page_icon="📊",
    layout="wide"
)

# Custom CSS (🔥 makes it look modern)
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.main {
    background-color: #0e1117;
}
h1 {
    text-align: center;
    color: #4CAF50;
}
.chat-bubble-user {
    background-color: #1f77b4;
    padding: 10px;
    border-radius: 10px;
    color: white;
    margin-bottom: 5px;
}
.chat-bubble-bot {
    background-color: #2c2f36;
    padding: 10px;
    border-radius: 10px;
    color: white;
    margin-bottom: 5px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1>📊 Data Science AI Assistant</h1>", unsafe_allow_html=True)
st.caption("Multi-Agent RAG System • Powered by Groq")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    st.write("This assistant answers Data Science queries using your custom knowledge base.")

    st.markdown("---")
    st.markdown("### 💡 Example Questions")
    st.write("- What is EDA?")
    st.write("- Explain pandas groupby")
    st.write("- Real-world use of clustering")

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Input box
user_input = st.chat_input("💬 Ask your question here...")

if user_input:
    result = run_rag_pipeline(user_input)

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": result
    })

# Display messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f"<div class='chat-bubble-user'>🧑 {msg['content']}</div>",
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"<div class='chat-bubble-bot'>🤖 {msg['content']['answer']}</div>",
            unsafe_allow_html=True
        )

        # Expandable section (🔥 nice touch)
        with st.expander("📌 Sources & Confidence"):
            st.write("Sources:", ", ".join(msg["content"]["sources"]))
            st.write("Confidence:", msg["content"]["confidence"])