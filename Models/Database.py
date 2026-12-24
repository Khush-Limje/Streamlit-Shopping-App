import mysql.connector
import tomllib    
import os
import pandas as pd
from Models.Food import Food

class Database:

    def __init__(self):
        config_path = os.path.join(os.path.dirname(__file__),"config.toml")
        with open(config_path,"rb") as file:
            config = tomllib.load(file)          

        global __conn
        global __crsr
        __conn =  mysql.connector.connect(
            host = config["database"]["host"],
            user = config["database"]["username"],
            password = config["database"]["password"],
            database = config["database"]["database_name"])                

        __crsr = __conn.cursor()

    def InsertFood(self,food):
        try:      
            query:str = '''Insert into foods(FoodName,FoodDescription,FoodCategory,FoodPrice) Values(%s,%s,%s,%s)'''        
            __crsr.execute(query,(food.FoodName,food.FoodDescription,food.FoodCategory,food.FoodPrice))        
            __conn.commit()
            return __crsr.rowcount            
        except Exception as ex:        
            __conn.rollback()    
            __crsr.close()
            __conn.close()
            raise ex
            

    def DFShowFood(self):
        try:
            query:str = '''Select * from foods'''
            df = pd.read_sql_query(query,__conn)            
            __conn.close()
            return df                                

        except Exception as ex:
            __conn.close()
            raise ex
            
  
    def ShowFood(self):
        try:
            query:str = '''Select * from foods'''
            __crsr.execute(query)
            data = __crsr.fetchall()
            return data
        except Exception as ex:
            __conn.close()
            raise ex


    def OrderFood(self):   
        try:
            pass
        except Exception as ex:
            raise ex

        
        



        
            