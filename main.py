import streamlit as st
import mysql.connector

try:

    conn = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "",
        database = "msc")
    crsr = conn.cursor()
    
    ManageFoods = st.Page("ManageFoods.py",title="Manage Foods")
    Foods = st.Page("Foods.py",title="Foods")
    Orders = st.Page("Orders.py",title="Your orders")
    pg = st.navigation([ManageFoods,Foods,Orders])

    pg.run()
except Exception as ex:
    st.error(f"{ex}")
finally:
    conn.close()

 