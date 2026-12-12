'''

2. Count Characters

Using r+ mode:

Open a file
Read all contents
Print total number of characters
'''

with open("file1.txt","r+") as f:
    data=f.read()
    print("total charcter",len(data))