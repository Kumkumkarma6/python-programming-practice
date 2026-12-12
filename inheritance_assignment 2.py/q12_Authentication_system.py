'''
12. Authentication System
Problem Statement

Users can login using multiple methods.

Create:

abstract class Authentication

Child:

OTPAuth
GoogleAuth
FingerprintAuth

'''
from abc import ABC,abstractmethod

class Authentication(ABC):
    @abstractmethod
    def login(self):
        pass

class OTPAuth(Authentication):
    def __init__(self,otp):
        self.__otp=otp

    def login(self):
        if self.__otp=="1234":
            return "OTP Login Successful"
        else:
            return "Invalid OTP"

class GoogleAuth(Authentication):
    def __init__(self,email):
        self.__email=email

    def login(self):
        if self.__email:
            return "Google Login Successful"
        else:
            return "Google Login Failed"

class FingerprintAuth(Authentication):
    def __init__(self,fingerprint):
        self.__fingerprint=fingerprint

    def login(self):
        if self.__fingerprint==True:
            return "Fingerprint Login Successful"
        else:
            return "Fingerprint Not Matched"

otp=OTPAuth("1234")
google=GoogleAuth("kumkum@gmail.com")
fingerprint=FingerprintAuth(True)

print(otp.login())
print(google.login())
print(fingerprint.login())