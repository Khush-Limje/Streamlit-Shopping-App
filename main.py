import streamlit as st

try:
    ManageFoods = st.Page("ManageFoods.py",title="Manage Foods")
    Foods = st.Page("Foods.py",title="Foods")
    Orders = st.Page("Orders.py",title="Your orders")
    pg = st.navigation([ManageFoods,Foods,Orders])

    pg.run()
except Exception as ex:
    st.error(f"{ex}")
finally:
    pass

 