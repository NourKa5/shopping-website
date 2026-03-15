import streamlit as st
import uuid
import os

st.set_page_config(page_title="ShopAI 🛒", page_icon="🛒", layout="wide")

if "token" not in st.session_state:
    st.session_state.token = None
if "user" not in st.session_state:
    st.session_state.user = None
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "page" not in st.session_state:
    st.session_state.page = "🏠 Main"

with st.sidebar:
    st.title("🛒 ShopAI")
    st.markdown("---")
    if st.session_state.user:
        st.success(f"👤 {st.session_state.user['first_name']} {st.session_state.user['last_name']}")
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.token = None
            st.session_state.user = None
            st.session_state.page = "🏠 Main"
            st.rerun()
        if st.button("🗑️ Delete My Account", use_container_width=True, type="secondary"):
            import requests
            BACKEND = os.getenv("BACKEND_URL", "http://localhost:8000")
            r = requests.delete(f"{BACKEND}/auth/me",
                headers={"Authorization": f"Bearer {st.session_state.token}"})
            if r.status_code == 200:
                st.success("Account deleted.")
                st.session_state.token = None
                st.session_state.user = None
                st.rerun()
    else:
        st.info("👤 Visitor")
    st.markdown("---")
    pages = ["🏠 Main", "🛒 My Orders", "❤️ Favorites", "🤖 Chat Assistant"]
    for p in pages:
        if st.button(p, use_container_width=True,
                     type="primary" if st.session_state.page == p else "secondary"):
            st.session_state.page = p
            st.rerun()

page = st.session_state.page
if page == "🏠 Main":
    exec(open("pages/main_page.py").read())
elif page == "🛒 My Orders":
    exec(open("pages/order_page.py").read())
elif page == "❤️ Favorites":
    exec(open("pages/favorites_page.py").read())
elif page == "🤖 Chat Assistant":
    exec(open("pages/chat_page.py").read())
