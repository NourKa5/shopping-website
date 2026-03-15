import streamlit as st
import requests
import pandas as pd
import os

BACKEND = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("❤️ My Favorites")
st.markdown("---")

if not st.session_state.token:
    st.warning("🔐 Please login to view your favorites.")
    st.stop()

headers = {"Authorization": f"Bearer {st.session_state.token}"}
r = requests.get(f"{BACKEND}/favorites/", headers=headers)
favs = r.json() if r.status_code == 200 else []

if not favs:
    st.info("💔 No favorites yet. Add items from the Main page!")
else:
    df = pd.DataFrame(favs)[["item_id", "item_name", "price", "stock", "category"]]
    df.columns = ["ID", "Name", "Price ($)", "Stock", "Category"]
    df["Price ($)"] = df["Price ($)"].apply(lambda x: f"${float(x):.2f}")
    df["Stock"] = df["Stock"].apply(lambda x: f"{x}" if int(x) > 0 else "❌ Out of Stock")
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("🗑️ Remove from Favorites")
        fav_map = {f["item_id"]: f["item_name"] for f in favs}
        rem_sel = st.selectbox("Select item to remove", list(fav_map.keys()),
                               format_func=lambda x: fav_map[x])
        if st.button("💔 Remove from Favorites", use_container_width=True):
            r2 = requests.delete(f"{BACKEND}/favorites/{rem_sel}", headers=headers)
            if r2.status_code == 200:
                st.success(r2.json().get("message", "Removed!"))
                st.rerun()
            else:
                st.error(r2.json().get("detail", "Error"))

    with c2:
        st.subheader("🛒 Add to Order from Favorites")
        in_stock_favs = [f for f in favs if int(f["stock"]) > 0]
        if in_stock_favs:
            ord_map = {f["item_id"]: f"{f['item_name']} — ${f['price']}" for f in in_stock_favs}
            ord_sel = st.selectbox("Select item", list(ord_map.keys()),
                                   format_func=lambda x: ord_map[x], key="fav_ord")
            qty = st.number_input("Quantity", min_value=1, value=1, key="fav_qty")
            if st.button("🛒 Add to Order", type="primary", use_container_width=True):
                r2 = requests.post(f"{BACKEND}/orders/add-item",
                    json={"item_id": ord_sel, "quantity": qty}, headers=headers)
                if r2.status_code == 200:
                    st.success(r2.json().get("message", "Added to order!"))
                else:
                    st.error(r2.json().get("detail", "Error"))

st.markdown("---")
st.subheader("➕ Add New Item to Favorites")
all_r = requests.get(f"{BACKEND}/items/")
all_items = all_r.json() if all_r.status_code == 200 else []
fav_ids = {f["item_id"] for f in favs}
addable = [i for i in all_items if i["id"] not in fav_ids]
if addable:
    add_map = {i["id"]: f"{i['name']} — ${i['price']}" for i in addable}
    add_sel = st.selectbox("Choose item", list(add_map.keys()),
                           format_func=lambda x: add_map[x])
    if st.button("❤️ Add to Favorites", use_container_width=True):
        r2 = requests.post(f"{BACKEND}/favorites/{add_sel}", headers=headers)
        if r2.status_code == 200:
            st.success(r2.json().get("message", "Added!"))
            st.rerun()
        else:
            st.error(r2.json().get("detail", "Error"))
else:
    st.info("All available items are already in your favorites!")
