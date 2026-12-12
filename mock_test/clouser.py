def outer():
    counter=0
    def inner():
        nonlocal counter
        counter+=1
        return counter
    return inner
counter=outer()
print(counter())