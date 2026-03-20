import streamlit as st
from groq import Groq
import os

client = Groq(api_key=st.secrets["GROQ_API_KEY"])
from groq import Groq



st.set_page_config(page_title="Student Helper Bot", page_icon="🎓")
st.title("🎓 Smart Student Helper Bot")
st.write("NeoStats AI Engineer Case Study - By Touheed")


st.markdown("### ⚙️ Chat Settings")
response_mode = st.radio(
    "Choose how you want the bot to answer:", 
    ("Concise (Short & to the point)", "Detailed (In-depth explanation)"), 
    horizontal=True
)

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask your study question here (e.g., 'What is Python?')..."):
    

    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    system_instruction = "You are a helpful AI study assistant."
    if "Concise" in response_mode:
        system_instruction += " Give a very short, summarized, and concise answer."
    else:
        system_instruction += " Give a highly detailed, step-by-step, and in-depth explanation."

    api_messages = [{"role": "system", "content": system_instruction}]
    for msg in st.session_state.messages:
        api_messages.append({"role": msg["role"], "content": msg["content"]})

    with st.chat_message("assistant"):
        try:
            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=api_messages,
                temperature=0.7,
            )
            bot_reply = completion.choices[0].message.content
            st.markdown(bot_reply)
            st.session_state.messages.append({"role": "assistant", "content": bot_reply})
        except Exception as e:
            st.error(f"Oh no, error aagaya: {e}")