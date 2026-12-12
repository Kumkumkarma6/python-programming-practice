'''
10. Loan Interest Calculator
Problem Statement

Banks offer different interest rates.

Create:

abstract class Loan

Child:

HomeLoan
CarLoan
EducationLoan
Formula

Interest=
100
P×R×T


'''
from abc import ABC,abstractmethod

class Loan(ABC):
    @abstractmethod
    def calculate_interest(self,p,t):
        pass

class HomeLoan(Loan):
    def calculate_interest(self,p,t):
        r=8
        interest=(p*r*t)/100
        return interest

class CarLoan(Loan):
    def calculate_interest(self,p,t):
        r=10
        interest=(p*r*t)/100
        return interest

class EducationLoan(Loan):
    def calculate_interest(self,p,t):
        r=5
        interest=(p*r*t)/100
        return interest

home=HomeLoan()
car=CarLoan()
education=EducationLoan()

print("Home Loan Interest: ",home.calculate_interest(5000000,5))
print("Car Loan Interest: ",car.calculate_interest(100000,2))
print("Education Loan Interest: ",education.calculate_interest(50000,2))