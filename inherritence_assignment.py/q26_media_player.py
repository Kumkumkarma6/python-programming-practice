'''
26. Media Player

Abstract:

MediaPlayer

Derived:

AudioPlayer
VideoPlayer


'''
from abc import ABC,abstractmethod
class MediaPlayer(ABC):
    def __init__(self,meadia_name,duration):
        self.__meadia_name=meadia_name
        self.__duration=duration
    def display_details(self):
        print("media name :",self.__meadia_name)
        print("duration : ",self.__duration)
    @abstractmethod
    def play(self):
        pass
    @abstractmethod
    def pause(self):
        pass
class AudioPlayer(MediaPlayer):
    def __init__(self, meadia_name, duration,is_play,is_paused):
        self.__is_play=is_play
        self.__is_paused=is_paused
        super().__init__(meadia_name, duration)
    def display_details(self):
        return super().display_details()
    def play(self):
        if not self.__is_play:
            self.__is_play=True
            self.__is_paused=False
            print("audio playing")
        else:
            print("audio alredy played")
    def pause(self):
        if not self.__is_paused:
            self.__is_play=False
            self.__is_paused=True
            print("audio paused")
        else:
            print("audio alredy paused")
        

class VideoPlayer(MediaPlayer):
        def __init__(self, meadia_name, duration,is_play,is_paused):
          self.__is_play=is_play
          self.__is_paused=is_paused
          super().__init__(meadia_name, duration)
        def display_details(self):
           return super().display_details()
        def play(self):
           if not self.__is_play:
              self.__is_play=True
              self.__is_paused=False
              print("video playing")
           else:
               print("video alredy played")
        def pause(self):
           if not self.__is_paused:
              self.__is_paused=True
              self.__is_play=False
              print("video paused")
           else:
            print("video alredy paused")
v1=VideoPlayer("video",30,False,True)
v1.play()
v1.pause()
a1=AudioPlayer("Audio",10,True,False)
a1.play()
a1.pause()

    
        
