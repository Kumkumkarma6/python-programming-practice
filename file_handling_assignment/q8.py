'''

8. Line Number Writer

Using a+ mode:

Append lines like:

1. Apple
2. Mango
3. Banana

Automatically maintain numbering.

'''
with open("file1.txt","a+") as f:
    f.seek(0)
    data=f.readlines()

    count=len(data)

    f.seek(0,2)

    fruits=["Apple","Mango","Banana"]

    for fruit in fruits:
        count+=1
        f.write(f"{count}. {fruit}\n")


with open("file1.txt","r") as f:
    print(f.read())


    