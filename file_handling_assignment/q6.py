'''

6. Replace Specific Word

Using r+ mode:

Replace every occurrence of:

Python

with:

Java

'''
with open("file1.txt","w") as f:
    f.write("Python is easy. I love Python. Python is popular.")


with open("file1.txt","r+") as f:
    data=f.read()
    data=data.replace("Python","java")
    f.seek(0)
    f.write(data)
    f.truncate()
with open("file1.txt","r") as f:
    data=f.read()
    print(data)