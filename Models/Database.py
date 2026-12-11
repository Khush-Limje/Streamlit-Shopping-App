import mysql.connector
import tomllib    
import pandas as pd
from Models.Food import Food

class Database:

    def getConnection(self):
        try:
            with open("config.toml","rb") as file:
                config = tomllib.load(file)
                print(config["database"]["username"])

                conn =  mysql.connector.connect(
                    host = config["database"]["host"] ,
                    username = config["database"]["username"],
                    password = config["database"]["password"],
                    database = config["database"]["database_name"])                
                return conn
        except Exception as ex:
            raise ex

    def InsertFood(self,food):
        conn = None
        crsr = None
        try:      
            conn = self.getConnection()              
            crsr = conn.cursor() 
            query:str = '''Insert into foods(FoodName,FoodDescription,FoodCategory,FoodPrice) Values(%s,%s,%s,%s)'''        
            crsr.execute(query,(food.FoodName,food.FoodDescription,food.FoodCategory,food.FoodPrice))        
            conn.commit()
            print(crsr.rowcount)
            return crsr.rowcount            
        except Exception as ex:        
            if conn is not  None:
                conn.rollback()    
            raise ex
        finally:
            if crsr is not None:
                crsr.close()
            if conn is not None:
                conn.close()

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
        
        
        



        
            