'''
5. Cursor Position Practice

Using tell() and seek():

Write data to a file
Print cursor position after each operation
Move cursor to different locations
Intermediate Level

'''
with open("file1.txt","w") as f:
    data=f.write("welcome kumkum")
    f.tell()
    print(data)
    f.seek(0)
with open("file1.txt","r")as f:
    f.tell()
    f.seek(5)
    print(f.read())
with open("file1.txt","a+") as f:
    data=f.write("\n karma")
    f.tell()
    f.seek(0)
    print(f.read())