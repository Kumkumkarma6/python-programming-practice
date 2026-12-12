'''

9. Mini Notepad

Create menu:

1. Write File
2. Append File
3. Read File
4. Exit

Use proper file modes for each option.

'''
while True:

    print("\n===== MINI NOTEPAD =====")
    print("1. Write File")
    print("2. Append File")
    print("3. Read File")
    print("4. Exit")

    choice=int(input("Enter your choice: "))

    if choice==1:
        with open("notes.txt","w") as f:
            data=input("Enter content: ")
            f.write(data)
            print("File written successfully")

    elif choice==2:
        with open("notes.txt","a") as f:
            data=input("Enter content: ")
            f.write("\n"+data)
            print("Content appended successfully")

    elif choice==3:
        with open("notes.txt","r") as f:
            data=f.read()
            print("\nFile Content:")
            print(data)

    elif choice==4:
        print("Exiting Notepad...")
        break

    else:
        print("Invalid choice")