# 55) WAP to print all the odd numbers between two entered numbers
start=int(input("enetr the number"))
end=int(input("enter the number"))

for i in range(start,end+1):
    
        if i%2!=0:
            print(i,end=" ")
        else:
            pass