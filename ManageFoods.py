import streamlit as st
import mysql.connector
from Models.Food import Food
import pandas as pd

def getConnection() -> object:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="shoppingapp"
    )
    return conn

def InsertData(Foods:Food) -> int:
    try:
        conn = getConnection()
        crsr = conn.cursor()
        query:str = '''Insert into foods(FoodName,FoodDescription,FoodCategory,FoodPrice) Values(%s,%s,%s,%s)'''        
        crsr.execute(query,(Foods.FoodName,Foods.FoodDescription,Foods.FoodCategory,Foods.FoodPrice))        
        conn.commit()
        return crsr.rowcount
            
    except Exception as ex:
        st.error(f"{ex}")
        conn.rollback()
    
    finally:
        crsr.close()
        conn.close()

st.title("Manage Foods")
st.subheader("Hello Admin")

add,update,delete,show = st.tabs(["Add","Update","Delete","Show"])

with add:
    st.subheader("Add Food")
    with st.container():
        with st.form("Food_form"):
            FName:str = st.text_input("Food Name",key="Name")
            Fdest:str|None = st.text_area("Food Description",key="Description")
            Fcat:str = st.selectbox("Category",["Main Dish","Side Dish","Desert","Breakfast"],key="category")
            FPrice:float = st.number_input("Price",min_value=10.00,key="Price")
            submittted:bool = st.form_submit_button("Add Food")

            if submittted:
                food = Food(
                FoodName = FName,
                FoodDescription = Fdest,
                FoodCategory = Fcat,
                FoodPrice = FPrice
                )
                rows = InsertData(food)
                if rows > 0:
                    st.success("Food inserted to Database.")
                    data = [{
                        "Name":food.FoodName,
                        "Description":food.FoodDescription,
                        "Category":food.FoodCategory,
                        "Price":food.FoodPrice
                    }]
                    df = pd.DataFrame(data)
                    st.dataframe(df)
                else:
                    st.error("Food didn't inserted to database.")
            


with update:
    st.subheader("Update Food")

with delete:
    st.subheader("Delete Food")

with show: 
    st.subheader("Show Food")
    try:
        conn = getConnection()        
        query:str = '''Select * from foods'''
        df = pd.read_sql_query(query,conn)
        st.dataframe(df)
            
    except Exception as ex:
        st.error(f"{ex}")
    
    finally:
        conn.close()


