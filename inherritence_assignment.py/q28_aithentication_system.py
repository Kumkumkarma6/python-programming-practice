'''

28. Authentication System

Abstract:

Authentication

Derived:

OTPAuth
GoogleAuth
FacebookAuth

'''
from abc import ABC,abstractmethod
class Authentication(ABC):
    def __init__(self,user_name):
        self.__user_name =user_name
        self.__is_authenticated=False
    @abstractmethod
    def authenticate(self):
        pass
    def dispaly(self):
        print(f"user name :{self.__user_name}")
        print(f"authentication : {self.__is_authenticated}")
    def set_authentic(self,status):
        self.__is_authenticated=status
class OTPAuth(Authentication):
    def __init__(self, user_name,otp):
        super().__init__(user_name)
        self.__otp=otp
    def authenticate(self):
        OTP=input("enter your otp")
        if OTP==self.__otp:
            self.set_authentic(True)
            print("authentic user")
        else:
            self.set_authentic(False)
            print("incorrect otp")
    def dispaly(self):
        return super().dispaly()
class GoogleAuth(Authentication):
    def __init__(self, user_name,passward):
        super().__init__(user_name)
        self.__passward=passward
    def dispaly(self):
        return super().dispaly()
    def authenticate(self):
        passward=input("enter your passward")
        if passward==self.__passward:
            print("authenticated user")
            self.set_authentic(True)
        else:
            self.set_authentic(False)
            print("incorrect passward")
class FacebookAuth(Authentication):
    def __init__(self, user_name,otp,passward):
        super().__init__(user_name)
        self.__otp=otp
        self.__passward=passward
    def dispaly(self):
        return super().dispaly()
    def authenticate(self):
        otp=input("enter your otp")
        passward=input("enter your passward")
        if otp==self.__otp and passward==self.__passward:
            print("authentic user")
            self.set_authentic(True)
        else:
            print("incorrect passwrd or otp or both")
f1=FacebookAuth("kuku","1234","123")
f1.authenticate()
f1.dispaly()
        

o1=OTPAuth("kumkum","123")
o1.authenticate()
o1.dispaly()

g1=GoogleAuth("rina","12345")
g1.authenticate()
g1.dispaly()


    
        