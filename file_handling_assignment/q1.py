'''

1. Read and Modify First Word

Using r+ mode:

Create a file containing:

Hello World
Replace Hello with Hi
'''
with open("file1.txt","w") as f:
    data=f.write("hello world")



with open("file1.txt","r") as f:
    data=f.read()
    print(data)

with open("file1.txt","w") as f:
    data=f.write("hiii world")
    

with open("file1.txt","r") as f:
    data=f.read()
    print(data)

