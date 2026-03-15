import streamlit as st
import requests
import os

BACKEND = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("🛒 My Orders")
st.markdown("---")

if not st.session_state.token:
    st.warning("🔐 Please login to view your orders.")
    st.stop()

headers = {"Authorization": f"Bearer {st.session_state.token}"}
r = requests.get(f"{BACKEND}/orders/", headers=headers)
orders = r.json() if r.status_code == 200 else []

if not orders:
    st.info("📭 You have no orders yet. Start shopping on the Main page!")
    st.stop()

temp = [o for o in orders if o["status"] == "TEMP"]
closed = [o for o in orders if o["status"] == "CLOSE"]

# ── TEMP Order ────────────────────────────────────────────────────────────────
if temp:
    o = temp[0]
    st.subheader("🟡 Active Order — Pending")
    with st.container(border=True):
        if not o["order_items"]:
            st.info("Cart is empty.")
        for oi in o["order_items"]:
            c1, c2, c3, c4 = st.columns([4, 2, 2, 2])
            c1.write(f"**{oi['item_name']}**")
            c2.write(f"Qty: {oi['quantity']}")
            c3.write(f"${oi['price_at_purchase']:.2f}")
            if c4.button("🗑️ Remove", key=f"rm_{oi['item_id']}"):
                r2 = requests.delete(f"{BACKEND}/orders/remove-item/{oi['item_id']}", headers=headers)
                msg = r2.json().get("message", "")
                if r2.status_code == 200:
                    st.success(f"✅ {msg}")
                    st.rerun()
                else:
                    st.error(f"❌ {r2.json().get('detail', 'Error')}")
        st.markdown(f"### 💰 Total: ${o['total_price']:.2f}")
        st.markdown("---")
        default_addr = ""
        if st.session_state.user:
            city = st.session_state.user.get("city", "")
            country = st.session_state.user.get("country", "")
            default_addr = f"{city}, {country}".strip(", ")
        address = st.text_input("📦 Shipping Address", value=default_addr)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ Purchase Order", type="primary", use_container_width=True):
                if not address:
                    st.error("❌ Please enter a shipping address")
                else:
                    r2 = requests.post(f"{BACKEND}/orders/purchase",
                        json={"shipping_address": address}, headers=headers)
                    if r2.status_code == 200:
                        st.success(r2.json().get("message", "Order purchased!"))
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(f"❌ {r2.json().get('detail', 'Purchase failed')}")
        with col2:
            if st.button("🗑️ Delete Order", use_container_width=True):
                r2 = requests.delete(f"{BACKEND}/orders/temp", headers=headers)
                if r2.status_code == 200:
                    st.success("✅ Order deleted.")
                    st.rerun()

# ── Closed Orders ─────────────────────────────────────────────────────────────
if closed:
    st.markdown("---")
    st.subheader("✅ Order History")
    for o in closed:
        with st.expander(f"📦 Order #{o['id']} — ${o['total_price']:.2f} — {o['created_at'][:10]}"):
            for oi in o["order_items"]:
                st.write(f"• **{oi['item_name']}** × {oi['quantity']} — ${oi['price_at_purchase']:.2f}")
            st.write(f"📍 Shipped to: **{o['shipping_address']}**")
            st.write(f"📅 Date: {o['created_at'][:10]}")
