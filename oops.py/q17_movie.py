# 17. Write a Java program to create a class called "Movie" with attributes for title, director, actors, and reviews,
#  and methods for adding and retrieving reviews.

class Movie:
    def __init__(self,tittle,director,actors,reviews):
        self.__tittle=tittle
        self.__director=director
        self.__actors=actors
        self.__reviews=reviews
    def set_review(self):
        review=input("enter your reviews")
        self.__reviews.append(review)
        print("review added succesfully")
    def get_reviews(self):
        print("movie review is :")
        for review in self.__reviews:
            print(review)
    def display(self):
        print(f"movie tittle : {self.__tittle}")
        print(f"movie director : {self.__director}")
        print(f"movie actor : {self.__actors}")
        print(f"reviews : {self.__reviews}")
m1=Movie("dhurandhar","aaditya dhar",["ranveer sing","yami goutam"],["very good"])
m1.set_review()
m1.get_reviews()
#print(m1.set_review())
m1.display()
        
