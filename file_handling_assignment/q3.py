'''
3. Create and Write

Using w+ mode:

Create a file named notes.txt
Write 5 lines into it
Read and display all lines

'''
with open("notes.txt","w") as f:
    data=f.write("hiii\nhello\nkumkum\npython\n java")

with open("notes.txt","r") as f:
    data=f.read()
    print(data)