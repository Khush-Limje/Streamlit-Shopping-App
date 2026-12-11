import streamlit as st
import mysql.connector
from Models.Food import Food
from Models.Database  import Database
import pandas as pd

db = Database()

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
                rows = db.InsertFood(food)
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
    dataframe = db.ShowFood()
    st.dataframe(dataframe)
