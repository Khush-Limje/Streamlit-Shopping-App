import streamlit as st
import mysql.connector
import  sqlite3

def getConnection() -> mysql.connector.connect:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="shoppingapp"
    )
    return conn

def sqliteConnector() -> sqlite3.connect:
     liteconn = sqlite3.connect("MyOrders.db")
     litecrsr = liteconn.cursor()
     litecrsr.execute('''Create table if not exists Orders(
                        OrderId Int Primary key Auto Increament,
                        FoodId Int not null,
                        Quantity Int not null,
                        TimeStamp Date not null)''')
     return liteconn
     

st.title("Foods")
try:
    conn = getConnection()        
    crsr = conn.cursor()
    query:str = '''Select * from foods'''
    crsr.execute(query)
    data = crsr.fetchall()
    for i in data:
        with st.container():
            col1,col2,col3 = st.columns([1,2,1])

            with col1:
                st.image("C:/Users/ADMIN/Downloads/taco.png")
                
            with col2:
                content,price = st.columns([1,1])
                with content:
                    st.write(i[1])
                    st.write(i[2])
                    st.write(i[3])
                    
                with price:
                    st.metric("Price",i[4])
                                                            
            with col3:
                 if st.button("Order",key=f"order{[i]}"):
                      pass 

except Exception as ex:
        st.error(f"{ex}")
    
finally:
        conn.close()




