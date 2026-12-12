'''
35. Messaging Application

Methods:

send_message()

Implement:

WhatsApp
Telegram
Signal


'''
from abc import ABC,abstractmethod
class Message(ABC):
     @abstractmethod
     def send_message(self):
        pass
     def validate_msg(self):
        pass
class WhatsApp(Message):
    def __init__(self,receiver,message):
        self.__receiver=receiver
        self.__message=message
    def send_message(self):
        print(f"whattsap message send to : {self.__receiver} ")
        print(f"message : {self.__message}")

class Telegram(Message):
    def __init__(self,receiver,message):
        self.__receiver=receiver
        self.__message=message
    def send_message(self):
        print(f"telegram message send to : {self.__receiver} ")
        print(f"message : {self.__message}")

class Signal(Message):
    def __init__(self,receiver,message):
        self.__receiver=receiver
        self.__message=message
    def send_message(self):
        print(f"signal message send to : {self.__receiver} ")
        print(f"message : {self.__message}")
s1=Signal("kumkum","hiii")
s1.send_message()
t1=Telegram("kuku","good morning")
t1.send_message()
w1=WhatsApp("rina","how do you do")
w1.send_message()
        
        