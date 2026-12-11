import mysql.connector
import tomllib    
import pandas as pd
from Food import Food

class Database:

    def getConnection(self) -> mysql.connector.connect | tuple:
        try:
            with open("config.toml","rb") as file:
                config = tomllib.load(file)
                print(config["database"]["username"])

                conn =  mysql.connector.connect(
                    host = config["database"]["root"] ,
                    username = config["database"]["username"],
                    password = config["database"]["password"],
                    database = config["database"]["database_name"])
                cursor = conn.cursor() 
                return (conn,cursor)
        except Exception as ex:
            return ex

    def InsertFood(self,food):
        try:      
            conn = self.getConnection()  
            crsr = conn.cursor()
            query:str = '''Insert into foods(FoodName,FoodDescription,FoodCategory,FoodPrice) Values(%s,%s,%s,%s)'''        
            crsr.execute(query,(food.FoodName,food.FoodDescription,food.FoodCategory,food.FoodPrice))        
            conn.commit()
            return crsr.rowcount
            
        except Exception as ex:        
            conn.rollback()
    
        finally:
            crsr.close()
            conn.close()

    def ShowFood(self):
        try:
            conn = self.getConnection()
            query:str = '''Select * from foods'''
            df = pd.read_sql_query(query,conn)            
            return df                    
        except Exception as ex:
            print(f"{ex}")
            
        finally:
            conn.close()
        
        
        pass



        
            