# print x^y using for loop
x=int(input("enter the number  X:"))
y=int(input("enter the power: Y"))
power=1
for i in range(y):
    power*=x
print(power)
