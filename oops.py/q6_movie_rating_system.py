'''
Movie Rating System
Create a class Movie with fields: name, genre, and rating.
Use setters and create a method isHit() that returns true if rating ≥ 8.0.

'''
class Movie:
    def __init__(self):
        self.__name=""
        self.__genre=""
        self.__rating=0
    def set_name(self,name):
        self.__name=name
    def set_genre(self,genre):
        self.__genre=genre
    def set_rating(self,rating):
        self.__rating=rating
    def isHit(self):
        hit=True
        if self.__rating<8.0:
            hit=False
        return hit
m1=Movie()
m1.set_name("hanuman ansh")
m1.set_genre("spritual")
m1.set_rating(7.0)
hit=m1.isHit()
print(hit)
