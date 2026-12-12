# 15. Write a Java program to create a class called "MusicLibrary" with a collection of songs and methods to add and remove songs,
# and to play a random song.
import random
class MusicLibrary:
    def __init__(self):
        self.__songs=[]
    def add_song(self,song):
        self.__songs.append(song)
        print("yours song is added")
    def remove_song(self,song):
        if song in self.__songs:
           self.__songs.remove(song)
           print("yous song is removed")
        else:
            print("song is not in list")
    def play_rendom_song(self):
        if self.__songs:
            song=random.choice(self.__songs)
            print("now play :",song)
    def display(self):
        print(f"your  MusicLibrary : {self.__songs}")
m1=MusicLibrary()
m1.add_song("Shape of You")
m1.add_song("perfect")
m1.add_song("blank paper")
m1.add_song("blue moon")
m1.remove_song("blank paper")
m1.play_rendom_song()
m1.display()
# "blank paper","paper rings"

    

    