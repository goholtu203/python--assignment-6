"""
Library Management System

Task:
- Create functions to manage a library using dictionaries and lists.
- Each book is stored in a dictionary with fields: { "id": int, "title": str, "author": str, "available": bool }
- Users can borrow and return books.
- Support *args for searching books by multiple fields (title, author).
- Support **kwargs for adding optional book details like "year", "genre".


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Books as a Book class.
- Library as a Library class with borrow() and return() methods.
"""

library = []

def add_book(**book):
    """Add a new book into the library with flexible details."""
    if "id" not in book:
        return "Book must have an ID!"

    for existing_book in library:
        if existing_book["id"] == book["id"]:
            return f"Book '{existing_book['title']}' already exists in the library."

    library.append(book)
    return f"Book '{book['title']}' added successfully!"
print(add_book(id = 1, title="Chike and the river", author = "John" ,available= True))

def search_books(*search_param):
    """Search for books by multiple keywords (title, author).
    return books that match search description.
    """
    results = []

    for existing_book in library:
        for value in existing_book.values():
            for term in search_param:
                if term.lower() in str(value).lower():
                    results.append(existing_book)
                    break  
            else:
                continue
            break

    return results
#print(search_books("John"))

def borrow_book(book_id):
    """Borrow a book if available (msg: You borrowed {book_title}).
        else-> msg: Book {book_title} not available
    """
    borrowed_books = []
    for existing_book in library:
        if book_id == existing_book["id"]:
            borrowed_books.append(existing_book)
            print(f"You borrowed {existing_book['title']}")
            existing_book['avalable'] = False

        else:
            print(f"book with ID {book_id} not found")
    return borrowed_books

print(borrow_book(1))