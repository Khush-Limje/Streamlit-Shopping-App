import streamlit as st
from Models.Product import Product

def add_to_cart(product):
    cart = st.session_state.cart
    pid = product["id"]
    current = cart.get(pid, {}).get("quantity", 0)
    if current >= product["stock"]:
        st.warning("You have added all available stock.")
        return
    cart[pid] = {
        "id": pid, "name": product["name"], "price": float(product["price"]),
        "image_url": product.get("image_url") or "", "stock": product["stock"],
        "quantity": current + 1
    }
    st.toast(f"{product['name']} added to cart!")

def render():
    st.markdown("""
    <div class="hero">
      <div class="hero-copy"><div class="eyebrow">THE EVERYDAY EDIT</div>
      <h1>Find something<br>you’ll love.</h1>
      <p>Discover thoughtful picks for your everyday life.</p></div>
      <div class="hero-art">🛍️</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<h2 class='section-title'>Explore products</h2>", unsafe_allow_html=True)
    c1, c2 = st.columns([2, 1])
    with c1:
        search = st.text_input("Search products", placeholder="Search by product name...")
    with c2:
        try:
            categories = ["All"] + st.session_state.db.get_categories()
        except Exception:
            categories = ["All"]
        category = st.selectbox("Category", categories)
    try:
        products = st.session_state.db.get_products(search, category)
    except Exception as exc:
        st.error(f"Could not load products: {exc}")
        return
    if not products:
        st.info("No products found. Try another search or category.")
        return
    cols = st.columns(3)
    for index, product in enumerate(products):
        with cols[index % 3]:
            image = product.get("image_url")
            if image:
                st.image(image, use_container_width=True)
            else:
                st.markdown("<div class='product-placeholder'>✦</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='product-category'>{product['category']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='product-name'>{product['name']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='product-description'>{product['description'] or ''}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='product-price'>{Product.display_price(product['price'])}</div>", unsafe_allow_html=True)
            if product["stock"] > 0:
                if st.button("＋ Add to cart", key=f"add_{product['id']}", use_container_width=True):
                    add_to_cart(product)
            else:
                st.button("Out of stock", key=f"out_{product['id']}", disabled=True, use_container_width=True)
