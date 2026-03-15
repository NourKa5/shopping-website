import streamlit as st
import requests
import pandas as pd
import os

BACKEND = os.getenv("BACKEND_URL", "http://backend:8000")

st.title("🛒 ShopAI - Your Smart Store")
st.caption("Find the best products at the best prices")
st.markdown("---")

# ── Search bar ────────────────────────────────────────────────────────────────
with st.expander("🔍 Search & Filter Items", expanded=True):
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        search_names = st.text_input("Item name(s)", placeholder="sun, table, phone")
    with col2:
        min_price = st.number_input("Min Price ($)", min_value=0.0, value=0.0, step=1.0)
    with col3:
        max_price = st.number_input("Max Price ($)", min_value=0.0, value=0.0, step=1.0)
    with col4:
        min_stock = st.number_input("Min Stock", min_value=0, value=0)
    with col5:
        max_stock = st.number_input("Max Stock", min_value=0, value=0)
    search_clicked = st.button("🔍 Search", type="primary", use_container_width=True)
    if st.button("🔄 Clear Search", use_container_width=True):
        st.rerun()

# ── Load items ────────────────────────────────────────────────────────────────
def load_items():
    # Only search if user actually clicked Search AND entered something
    has_filter = search_names or min_price > 0 or max_price > 0 or min_stock > 0 or max_stock > 0
    if search_clicked and has_filter:
        params = {}
        if search_names:
            params["names"] = search_names
        if min_price > 0:
            params["min_price"] = min_price
        if max_price > 0:
            params["max_price"] = max_price
        if min_stock > 0:
            params["min_stock"] = min_stock
        if max_stock > 0:
            params["max_stock"] = max_stock
        r = requests.get(f"{BACKEND}/items/search", params=params)
        if r.status_code == 404:
            st.warning("⚠️ No items found matching your search criteria.")
            return []
        return r.json() if r.status_code == 200 else []
    # Default: load all items
    r = requests.get(f"{BACKEND}/items/")
    return r.json() if r.status_code == 200 else []

items = load_items()

# ── Items grid ────────────────────────────────────────────────────────────────
if items:
    st.subheader(f"📦 Available Items ({len(items)} found)")
    df = pd.DataFrame(items)[["id", "name", "category", "price", "stock", "description"]]
    df.columns = ["ID", "Name", "Category", "Price ($)", "Stock", "Description"]
    df["Price ($)"] = df["Price ($)"].apply(lambda x: f"${float(x):.2f}")
    df["Stock"] = df["Stock"].apply(lambda x: f"{x}" if int(x) > 0 else "❌ Out of Stock")
    st.dataframe(df, use_container_width=True, hide_index=True)

    if st.session_state.token:
        st.markdown("---")
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("🛒 Add to Order")
            in_stock = [i for i in items if int(i.get("stock", 0)) > 0]
            if in_stock:
                item_map = {i["id"]: f"{i['name']} — ${i['price']}" for i in in_stock}
                sel_id = st.selectbox("Select item", list(item_map.keys()),
                                      format_func=lambda x: item_map[x], key="order_sel")
                qty = st.number_input("Quantity", min_value=1, value=1, key="order_qty")
                if st.button("🛒 Add to Order", type="primary", use_container_width=True):
                    r = requests.post(f"{BACKEND}/orders/add-item",
                        json={"item_id": sel_id, "quantity": qty},
                        headers={"Authorization": f"Bearer {st.session_state.token}"})
                    if r.status_code == 200:
                        st.success(r.json().get("message", "Added!"))
                    else:
                        st.error(f"❌ {r.json().get('detail', 'Failed')}")
            else:
                st.info("No items currently in stock.")
        with c2:
            st.subheader("❤️ Add to Favorites")
            all_map = {i["id"]: f"{i['name']} — ${i['price']}" for i in items}
            fav_id = st.selectbox("Select item", list(all_map.keys()),
                                  format_func=lambda x: all_map[x], key="fav_sel")
            if st.button("❤️ Add to Favorites", use_container_width=True):
                r = requests.post(f"{BACKEND}/favorites/{fav_id}",
                    headers={"Authorization": f"Bearer {st.session_state.token}"})
                if r.status_code == 200:
                    st.success(r.json().get("message", "Added to favorites!"))
                else:
                    st.error(f"❌ {r.json().get('detail', 'Failed')}")
    else:
        st.info("🔐 Login or create an account to shop.")
        st.markdown("---")
        tab1, tab2 = st.tabs(["🔐 Login", "📝 Create Account"])
        with tab1:
            username = st.text_input("Username", key="lu")
            password = st.text_input("Password", type="password", key="lp")
            if st.button("Login", type="primary", use_container_width=True):
                r = requests.post(f"{BACKEND}/auth/login",
                    json={"username": username, "password": password})
                if r.status_code == 200:
                    d = r.json()
                    st.session_state.token = d["access_token"]
                    st.session_state.user = d["user"]
                    st.success("✅ Logged in successfully!")
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password")
        with tab2:
            with st.form("reg"):
                c1, c2 = st.columns(2)
                with c1:
                    fn = st.text_input("First Name *")
                    ln = st.text_input("Last Name *")
                    email = st.text_input("Email *")
                    phone = st.text_input("Phone")
                with c2:
                    uname = st.text_input("Username *")
                    pwd = st.text_input("Password *", type="password")
                    country = st.text_input("Country")
                    city = st.text_input("City")
                if st.form_submit_button("✅ Create Account", type="primary", use_container_width=True):
                    if not all([fn, ln, email, uname, pwd]):
                        st.error("❌ Please fill all required fields (*)")
                    else:
                        r = requests.post(f"{BACKEND}/auth/register", json={
                            "first_name": fn, "last_name": ln, "email": email,
                            "phone": phone, "username": uname, "password": pwd,
                            "country": country, "city": city})
                        if r.status_code == 201:
                            st.success("✅ Account created! Please login.")
                        else:
                            st.error(f"❌ {r.json().get('detail', 'Registration failed')}")
