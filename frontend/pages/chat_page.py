import streamlit as st
import requests
import uuid
import os

BACKEND = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("🤖 AI Shopping Assistant")
st.caption("Ask me anything about our products! Limited to 5 prompts per session.")
st.markdown("---")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

r = requests.get(f"{BACKEND}/chat/prompts-remaining/{st.session_state.session_id}")
used, remaining = 0, 5
if r.status_code == 200:
    d = r.json()
    used = d["prompts_used"]
    remaining = d["prompts_remaining"]

cols = st.columns([3, 1])
with cols[0]:
    st.progress(used / 5, text=f"Prompts used: {used} / 5")
with cols[1]:
    if st.button("🔄 New Session", use_container_width=True):
        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.chat_history = []
        st.rerun()

st.markdown("---")

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if remaining > 0:
    prompt = st.chat_input("Ask about our products... e.g. What headphones do you have?")
    if prompt:
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                r2 = requests.post(f"{BACKEND}/chat/",
                    json={"message": prompt, "session_id": st.session_state.session_id})
                if r2.status_code == 200:
                    resp = r2.json()
                    reply = resp["response"]
                    st.write(reply)
                    st.session_state.chat_history.append({"role": "assistant", "content": reply})
                    if resp["prompts_remaining"] == 0:
                        st.warning("⚠️ You have used all 5 prompts for this session. Click New Session to continue.")
                    st.rerun()
                else:
                    st.error("❌ Chat assistant is currently unavailable. Please try again later.")
else:
    st.error("🚫 You have used all 5 prompts for this session.")
    st.info("Click **New Session** above to start a fresh session.")
