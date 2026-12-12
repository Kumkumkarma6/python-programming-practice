'''
15. Cricket Team Management
Problem

Create player management system.

Requirements

Each player:

name
role
runs scored
Functionalities
Update runs
Display statistics
Maintain total players
Additional Challenge

Find highest scorer among all players.
'''
class Cricket_team:
    __count=0
    __players=[]
    def __init__(self,name,role,run_scored):
        Cricket_team.__count+=1
        self.__name=name
        self.__role=role
        self.__run_scored=run_scored
        Cricket_team.__players.append(self)
    @classmethod
    def total_players(cls):
        return cls.__count
    def update_run(self):
        run=int(input("enter newly run"))
        if run<0:
            print("enter valid runn")
        else:
           self.__run_scored+=run
           print("your run score updated")
    
    def display_statics(self):
        print("player name :",self.__name)
        print("player role :",self.__role)
        print("run scored",self.__run_scored)
    @classmethod
    def higest_score(cls):
        if not cls.__players:
            print("not palyer avialble")
        else:
            high_score=max(cls.__players)
            print("palyer name :")
            print("higest score :",high_score)

p1=Cricket_team("virat","captain",88)
p2=Cricket_team("rohit","boller",90)
p1.update_run()
p1.display_statics()
print("total palyers",Cricket_team.total_players())
print("High score",Cricket_team.higest_score())
