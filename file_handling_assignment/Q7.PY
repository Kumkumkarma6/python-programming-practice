'''


7. Copy File Content

Using file modes:

Read one file
Write contents into another file


'''
with open("file1.txt","r") as f:
    data=f.read()
    print(data)

with open("notes.txt","w") as f:
    f.write(data)