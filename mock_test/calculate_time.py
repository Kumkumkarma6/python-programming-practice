'''
Create a decorator named calculate_time that:
1. Accepts a function as an argument.
2. Prints "Function execution started" before calling the original function.
3. Calls the original function.
4. Prints "Function execution completed" after calling it.
5. Returns the original function's result.


'''
def calculate_time(func):
    def wraper(*args):
        print("function execution start")
        result=func(*args)
        return result
    return wraper
@calculate_time
def add(*args):
    total=0
    a,b,c,d,e=args
    total+=a+b+c+d+e
    print("function execution completed")
    return total
total=add(10,20,30,40,50)
print(total)



