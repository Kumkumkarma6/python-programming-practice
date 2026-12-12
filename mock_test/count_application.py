'''
Create a function counter() that:
1. Contains a variable count = 0.
2. Defines an inner function increment().
3. Every time increment() is called, increase count by 1.
4. Return the inner function.
5. The counter value should be remembered between calls.


'''
def counter():
    count=0
    def increment():
        nonlocal count
        count+=1
        return count
    return increment
increment=counter()
print(increment())
print(increment())
print(increment())