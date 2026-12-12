'''
15. Sports Management
Player
CricketPlayer
Captain(CricketPlayer)

Add captain-specific functionality.

'''
class Player:
    def __init__(self,id,name):
        self.__id=id
        self.__name=name
    def get_details(self):
        return self.__id,self.__name
class CricketPlayer(Player):
    def __init__(self, id, name,sport_name,jusry_num):
        super().__init__(id, name)
        self.__sport_name=sport_name
        self.__jursy_num=jusry_num
    def display(self):
        id,name=self.get_details()
        print(f"id :{id}")
        print(f"name : {name}")
        print(f"sport name : {self.__sport_name}")
        print(f"jursy number :{self.__jursy_num}")
class Captain(CricketPlayer):
    def __init__(self, id, name, sport_name, jusry_num,role):
        super().__init__(id, name, sport_name, jusry_num)
        self.__role=role
    def display(self):
        print(f"role : {self.__role}") 
        return super().display()
c1=Captain(101,"ms","cricket",7,"captain")
c1.display()
    
    