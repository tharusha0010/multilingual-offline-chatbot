import streamlit as st
import ollama
import re

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Multilingual AI Assistant",
    page_icon="🤖",
    layout="centered"
)

# =====================================
# LANGUAGE DETECTION HELPER
# =====================================

def detect_language(text):
    if re.search(r'[\u0D80-\u0DFF]', text):
        return "Sinhala"
    elif re.search(r'[\u0B80-\u0BFF]', text):
        return "Tamil"
    else:
        return "English"

# =====================================
# CSS STYLING
# =====================================

st.markdown("""
<style>

.stApp {
    background-color: #f0f2f5;
    color: #111827;
}

.user-bubble {
    background-color: #dcf8c6;
    color: black;
    padding: 10px;
    border-radius: 15px;
    margin-bottom: 10px;
}

.bot-bubble {
    background-color: white;
    color: black;
    padding: 10px;
    border-radius: 15px;
    margin-bottom: 10px;
}

div[data-testid="stChatInput"] textarea {
    color: #ffffff !important;
    caret-color: #ffffff !important;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# SYSTEM PROMPT
# =====================================

SYSTEM_PROMPT = {
    "role": "system",
    "content": """
You are a strict multilingual AI assistant.

RULES:
- Reply ONLY in the exact language and script requested.
- If Sinhala is requested, reply ONLY in Sinhala script. Do NOT include Romanized Sinhala (Singlish) or English translations in brackets.
- If Tamil is requested, reply ONLY in Tamil script. Do NOT include Romanized Tamil or English translations in brackets.
- If English is requested, reply ONLY in English.
- Never mix languages. Never add translations.
- Keep answers short and direct.
"""
}

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.success("🟢 Ollama Connected")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = [SYSTEM_PROMPT]
        st.rerun()

# =====================================
# CHAT MEMORY
# =====================================

if "messages" not in st.session_state:
    st.session_state.messages = [SYSTEM_PROMPT]

# =====================================
# TITLES
# =====================================

st.markdown(
    "<h2 style='text-align:center; color:#111827;'>🤖 Multilingual Offline Chatbot</h2>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#374151;'>Powered by Ollama + Gemma 3:4b</p>",
    unsafe_allow_html=True
)

# =====================================
# DISPLAY CHAT HISTORY
# =====================================

for message in st.session_state.messages:

    if message["role"] == "user":

        st.markdown(
            f"<div class='user-bubble'>{message['content']}</div>",
            unsafe_allow_html=True
        )

    elif message["role"] == "assistant":

        st.markdown(
            f"<div class='bot-bubble'>{message['content']}</div>",
            unsafe_allow_html=True
        )

# =====================================
# USER INPUT
# =====================================

prompt = st.chat_input("Type your message")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.rerun()

# =====================================
# GENERATE RESPONSE
# =====================================

if st.session_state.messages[-1]["role"] == "user":

    with st.spinner("Thinking..."):

        try:
            prompt_text = st.session_state.messages[-1]["content"]
            user_lang = detect_language(prompt_text)

            messages_to_send = st.session_state.messages.copy()
            messages_to_send[-1] = {
                "role": "user",
                "content": f"Reply ONLY in {user_lang}. Do not use any other language, transliteration, or translations.\n\nUser: {prompt_text}"
            }

            response = ollama.chat(
                model="gemma3:4b",
                messages=messages_to_send,
                keep_alive=-1,
                options={
                    "temperature": 0.2,
                    "num_ctx": 4096,
                    "num_predict": 256
                }
            )

            answer = response["message"]["content"]

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            st.rerun()

        except Exception as e:

            st.error("Could not connect to Ollama.")