import mysql.connector
import tomllib    

class Database:

    def getConnection(self) -> mysql.connector.connect|str:
        try:
            with open("config.toml","rb") as file:
                config = tomllib.load(file)
                print(config["database"]["username"])

                conn =  mysql.connector.connect(
                    host = config["database"]["root"] ,
                    username = config["database"]["username"],
                    password = config["database"]["password"],
                    database = config["database"]["database_name"])
                return conn

        except Exception as ex:
            return ex
            