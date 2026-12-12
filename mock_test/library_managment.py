'''
1. Create a Book class
- Constructor: title, author, isbn, price.
- All attributes must be private.
- Create __str__() to display book details.
2. Create a Library class
It should maintain a dictionary of books.

Dictionary structure:
books = {    "101": book_object,    "102": book_object}

Implement these methods:
1. add_book(book) – Add a book using ISBN as dictionary key.
2. remove_book(isbn) – Remove a book using ISBN.
3. search_book(isbn) – Display book details if found; otherwise print "Book not found".
4. display_books() – Display all available books.
5. __len__() – Return the total number of books.
3. Test your program
Create at least three books and perform these operations:
- Add all three books.
- Search for one book.
- Remove one book.
- Display all remaining books.
- Print total number of books using len(library).
Expected output
Book added successfully
Book added successfully
Book added successfully

Searching Book:
Title: Python Basics
Author: John
ISBN: 101
Price: 500

'''