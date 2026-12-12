'''
40. AI Chatbot System

Methods:

reply()

Implement:

SupportBot
SalesBot

'''
from abc import ABC,abstractmethod
class AIchatbot(ABC):
    @abstractmethod
    def reply(self,message):
        pass
class SupportBot(AIchatbot):
    def reply(self, message):
        message=message.lower()
        if "passward" in message:
            print("You can reset your password using Forgot Password.")
        elif "payment" in message:
            print("Please check your payment status in transaction history")
        elif "login" in message:
            print("Please check your username and password.")
        else:
            print("Please explain your problem in detail.")
class SalesBot(AIchatbot):
    def reply(self, message):
        message = message.lower()
        if "laptop" in message:
            print("We recommend our latest laptop starting at Rs45000.")
        elif "mobile" in message:
            print("We recommend our latest smartphone starting at Rs15000.")
        elif "headphones" in message:
             print("We have wireless headphones starting at Rs 2000.")
        else:
            print( "What product are you looking for?")

support=SupportBot()
sales=SalesBot()
support.reply("my login not working")
sales.reply("i want laptop")
