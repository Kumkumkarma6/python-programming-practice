'''
32. Database Interface

Methods:

connect()
disconnect()

Implement:

MySQL
MongoDB
PostgreSQL


'''
from abc import ABC,abstractmethod
class Database(ABC):
    @abstractmethod
    def connect(self):
        pass
    @abstractmethod
    def disconnect(self):
        pass

class MySQL(Database):
    def __init__(self,database_name,user_name,passward):
        self.__database_name=database_name
        self.__user_name=user_name
        self.__passward=passward
    def connect(self):
        print("----- mysql------")
        print(f"Connecting to MySQL: {self.__database_name}")
        print("MySQL connected successfully")
    def disconnect(self):
        print("mysql disconnected")
class MongoDB(Database):
    def __init__(self,database_name,connection_url):
        self.__databse_name=database_name
        self.__connection_url=connection_url
    def connect(self):
        print("------Mongo DB --------")
        print(f"connection to mango db : {self.__databse_name}")
        print("Monga DB sonnected succesfully")
    def disconnect(self):
        print("Monga DB disconnected ")
class PostgreSQL(Database):
        def __init__(self, database_name, username, password, host):
          self.__database_name=database_name
          self.__username=username
          self.__password=password
          self.__host=host
        def connect(self):
            print("-----postgre sQL-----")
            print(f"Connecting to PostgreSQL: {self.__database_name}")
            print(f"Host: {self.__host}")
            print("PostgreSQL connected successfully")
        def disconnect(self):
            print("postgresql disconnected")
databases=[MySQL("company", "root", "password"),
            MongoDB("company", "mongodb://localhost:27017"),
             PostgreSQL("company", "postgres", "password", "localhost")]
for db in databases:
    db.connect()
    db.disconnect()
        

