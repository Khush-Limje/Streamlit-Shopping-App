import mysql.connector
import tomllib    
import pandas as pd
from Models.Food import Food

class Database:

    def __init__(self):
        with open("config.toml","rb") as file:
            config = tomllib.load(file)                

        global __conn
        global __crsr
        __conn =  mysql.connector.connect(
            host = config["database"]["host"],
            username = config["database"]["username"],
            password = config["database"]["password"],
            database = config["database"]["database_name"])                

        __crsr = __conn.cursor()

    def InsertFood(self,food):
        try:      
            query:str = '''Insert into foods(FoodName,FoodDescription,FoodCategory,FoodPrice) Values(%s,%s,%s,%s)'''        
            __crsr.execute(query,(food.FoodName,food.FoodDescription,food.FoodCategory,food.FoodPrice))        
            __conn.commit()
#            print(crsr.rowcount)
            return __crsr.rowcount            
        except Exception as ex:        
            __conn.rollback()    
            raise ex
        finally:
            __crsr.close()
            __conn.close()

    def ShowFood(self):
        conn = None
        try:
            conn = self.getConnection()
            crsr = conn.cursor() 
            query:str = '''Select * from foods'''
            df = pd.read_sql_query(query,conn)            
            return df                    
        except Exception as ex:
            raise ex
            
        finally:            
            if conn is not None:
                conn.close()
        
        
        



        
            