import streamlit as st

def render():
    st.markdown("<h1 class='page-title'>Your shopping cart</h1><p class='muted'>Review your items before checkout.</p>", unsafe_allow_html=True)
    cart = st.session_state.cart
    if not cart:
        st.info("Your cart is empty. Visit Home to discover products.")
        if st.button("Continue shopping"):
            st.session_state.page = "Home"
            st.rerun()
        return

    total = 0.0
    for pid in list(cart.keys()):
        item = cart[pid]
        left, name_col, price_col, qty_col, remove_col = st.columns([1, 3, 1.3, 1.5, 1])
        with left:
            if item.get("image_url"):
                st.image(item["image_url"], width=75)
            else:
                st.markdown("🛍️")
        with name_col:
            st.markdown(f"**{item['name']}**")
            st.caption(f"Available stock: {item['stock']}")
        with price_col:
            st.write(f"₹{item['price']:.2f}")
        with qty_col:
            new_qty = st.number_input("Qty", min_value=1, max_value=max(1, item["stock"]),
                                      value=item["quantity"], key=f"qty_{pid}")
            cart[pid]["quantity"] = int(new_qty)
        with remove_col:
            if st.button("✕", key=f"remove_{pid}", help="Remove item"):
                del cart[pid]
                st.rerun()
        total += item["price"] * cart[pid]["quantity"]
        st.divider()

    st.markdown(f"<div class='total-line'><span>Order total</span><strong>₹{total:,.2f}</strong></div>", unsafe_allow_html=True)
    st.caption("Demo checkout: no real payment is collected.")
    if st.button("Place order", type="primary", use_container_width=True):
        try:
            items = list(cart.values())
            order_id = st.session_state.db.create_order(
                st.session_state.user["id"], items, total
            )
            st.session_state.cart = {}
            st.success(f"Order #{order_id} placed successfully!")
            st.session_state.page = "My Orders"
            st.rerun()
        except Exception as exc:
            st.error(f"Could not place order: {exc}")
    if st.button("Continue shopping"):
        st.session_state.page = "Home"
        st.rerun()
