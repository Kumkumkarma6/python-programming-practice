'''
49. Movie Streaming Platform

Features:

movies
subscriptions
watch history

Use abstract subscription plans.


'''
from abc import ABC,abstractmethod
class Subscriptions(ABC):
    @abstractmethod
    def featurs(self):
        pass
    def price(self):
        pass
class BasicPlan(Subscriptions):
    def __init__(self,feature,price):
        self.__feature=feature
        self.__price=price

    def featurs(self):
        return self.__feature

    def price(self):
        return self.__price
class PremiumPlan(Subscriptions):
    def __init__(self,feature,price):
        self.__feature=feature
        self.__price=price

    def featurs(self):
        return self.__feature

    def price(self):
        return self.__price

    
class Movie:
    def __init__(self,id ,tittle,genre):
        self.__movie_id=id
        self.__tittle=tittle
        self.__genre=genre

    def __str__(self):
        return f"movie id : {self.__movie_id} \n tittle : {self.__tittle} \n genre : {self.__genre}"

class WatchHistory:
    def __init__(self):
        self.__movie_watch = []

    def add_movie(self, movie):
        self.__movie_watch.append(movie)
        print("Movie added to watch history")

    def show_history(self):
        if not self.__movie_watch:
            print("Watch history is empty")
            return
  
    print("\n------ WATCH HISTORY ------")
    def watch_history(self):
       for movie in self.__movie_watch:
            print(movie)


    def remove_movie(self, movie):
        if movie in self.__movie_watch:
            self.__movie_watch.remove(movie)
            print("Movie removed from watch history")
        else:
            print("Movie not found in history")

m1 = Movie(101, "Inception", "Sci-Fi")
m2 = Movie(102, "Interstellar", "Sci-Fi")
m3 = Movie(103, "3 Idiots", "Comedy")
print(m1)
print(m2)
print(m3)

history = WatchHistory()

history.add_movie(m1)
history.add_movie(m2)
history.add_movie(m3)

history.show_history()

history.remove_movie(m2)

history.show_history()

        
