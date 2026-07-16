import streamlit as st
from transformers import pipeline
import time

# Page Configuration
st.set_page_config(page_title="Real-Time AI Chatbot", page_icon="💬")
st.title("💬 Real-Time Conversational Chatbot")
st.caption("A runtime NLP engine powered by Blenderbot.")

# Model cached load in memory
@st.cache_resource
def load_model():
    return pipeline("text2text-generation", model="facebook/blenderbot-400M-distill")

try:
    chatbot = load_model()
except Exception as e:
    st.error(f"Model loading failed: {e}")

# Session state setup for chat memory
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {"role": "assistant", "content": "Hi! Main aapka real-time assistant hoon. Aaj kis topic par baat karni hai?"}
    ]

# Render history
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User Input
if user_msg := st.chat_input("Apna message yahan type karein..."):
    st.session_state.chat_history.append({"role": "user", "content": user_msg})
    with st.chat_message("user"):
        st.write(user_msg)

    # Bot runtime response
    with st.chat_message("assistant"):
        text_placeholder = st.empty()
        
        try:
            bot_reply = chatbot(user_msg)[0]['generated_text']
        except Exception:
            bot_reply = "Sorry, pipeline mein processing issue aaya hai."

        # Dynamic word-by-word streaming animation
        running_response = ""
        for word in bot_reply.split():
            running_response += word + " "
            time.sleep(0.07) # simulate network stream latency
            text_placeholder.markdown(running_response + "▌")
            
        text_placeholder.markdown(running_response)
        
    st.session_state.chat_history.append({"role": "assistant", "content": running_response})