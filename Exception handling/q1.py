# 	Divide two numbers	ZeroDivisionError
try:
    a=int(input("enter number :"))
    b=int(input("enter numbers :"))
    c=a/b
    print(c)
except ValueError as e:
    print(f" {e} enter integer number")
except ZeroDivisionError as e:
    print(f"{e},denominator not be zero")
else:
    print("succesfully run")
finally:
    print("completed")



