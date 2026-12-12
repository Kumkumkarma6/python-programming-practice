'''

37. Social Login System

Methods:

login()

Implement:

GoogleLogin
GitHubLogin
LinkedInLogin

'''
from abc import ABC,abstractmethod
class SocialLogin(ABC):
    @abstractmethod
    def login(self):
       pass

class GoogleLogin(SocialLogin):
    def __init__(self):
        self.__email="kumkum@123"
        self.__passward="1234"
    def login(self):
        print("---Google Login----")
        email=input("enter your email")
        passward=input("enter your passward")
        if email==self.__email and passward==self.__passward:
            print("login succesfully")
        else:
            print("invalid passward or email")

class GitHubLogin(SocialLogin):
    def __init__(self):
        self.__username="kumkumkarma6"
        self.__passward="@123"
    def login(self):
        username=input("enter username")
        passward=input("enter your passward")
        print("--- github login----")
        if username==self.__username and passward==self.__passward:
            print("login succesfully")
        else:
            print("invalid username or passward")

class LinkedInLogin(SocialLogin):
    def __init__(self):
        self.__email="kumkum@123"
        self.__passward="1234"
    def login(self):
        print("---Linkdin Login----")
        email=input("enter your email")
        passward=input("enter your passward")
        if email==self.__email and passward==self.__passward:
            print("login succesfully")
        else:
            print("invalid passward or email")

print("1 for GoogleLogin")
print("2 for GitHubLogin")
print("3 for LinkedInLogin ")
choice=int(input("enter your choice"))
access= None
if choice==1:
    access=GoogleLogin()
elif choice==2:
    access=GitHubLogin()
elif choice==3:
    access=LinkedInLogin()
access.login()

