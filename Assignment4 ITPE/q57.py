# 57) WAP to print all the prime numbers between two entered numbers
start=int(input("enter the starting number"))
end=int(input("enter the ending number"))
for num in range(start,end+1):
    if num>1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print(num)






   
      
