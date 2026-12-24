import streamlit as st

def render():
    st.markdown("<h1 class='page-title'>My orders</h1><p class='muted'>A history of your ShopEase purchases.</p>", unsafe_allow_html=True)
    try:
        orders = st.session_state.db.get_orders(st.session_state.user["id"])
    except Exception as exc:
        st.error(f"Could not load orders: {exc}")
        return
    if not orders:
        st.info("You haven't placed any orders yet.")
        return
    for order in orders:
        with st.expander(
            f"Order #{order['id']}  ·  {order['created_at'].strftime('%d %b %Y, %I:%M %p')}  ·  ₹{float(order['total_amount']):,.2f}  ·  {order['status']}"
        ):
            items = st.session_state.db.get_order_items(order["id"])
            for item in items:
                st.write(f"**{item['product_name']}** — {item['quantity']} × ₹{float(item['unit_price']):,.2f}")
            st.caption(f"Order status: {order['status']}")
