'''
4. Append User Input

Using a+ mode:

Ask user for a sentence
Append it to a file
Display complete file content

'''
data=input("enter sentence")
with open("notes.txt","a+") as f:
    f.write(f"\n {data}")
    f.seek(0)
    print(f.read())
    