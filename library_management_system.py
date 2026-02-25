
def add_book(library):
    book_name = input("Enter book name: ")
    
    if book_name in library:
        print("Book already exists!\n")
        return
    
    author = input("Enter author name: ")
    
    library[book_name] = {
        "author": author,
        "available": True
    }
    
    print("Book added successfully!\n")



def borrow_book(library, borrowed_books):
    book_name = input("Enter book name to borrow: ")
    
    if book_name in library and library[book_name]["available"]:
        student_name = input("Enter student name: ")
        borrow_day = int(input("Enter borrowing day (number): "))
        
        due_day = borrow_day + 7
        
        library[book_name]["available"] = False
        
        borrowed_books[book_name] = {
            "student": student_name,
            "borrow_day": borrow_day,
            "due_day": due_day
        }
        
        print("Book borrowed successfully!")
        print("Due date (Day number):", due_day, "\n")
    else:
        print("Book not available!\n")



def return_book(library, borrowed_books):
    book_name = input("Enter book name to return: ")
    
    if book_name in borrowed_books:
        return_day = int(input("Enter return day (number): "))
        due_day = borrowed_books[book_name]["due_day"]
        
        late_days = return_day - due_day
        
        if late_days > 0:
            fine = late_days * 10
            print("Late fine is: ₹", fine)
        else:
            print("No fine!")
        
        library[book_name]["available"] = True
        del borrowed_books[book_name]
        
        print("Book returned successfully!\n")
    else:
        print("This book was not borrowed!\n")



def display_books(library, borrowed_books):
    print("\nLibrary Books:")
    
    for book in library:
        author = library[book]["author"]
        status = "Available"
        user = "-"
        due = "-"
        
        if book in borrowed_books:
            status = "Borrowed"
            user = borrowed_books[book]["student"]
            due = borrowed_books[book]["due_day"]
        
        print("Title:", book)
        print("Author:", author)
        print("Status:", status)
        print("Borrowed By:", user)
        print("Due Day:", due)
        print("-------------------------")
    
    print("Total Books:", len(library), "\n")


def main():
    library = {
        "Python Programming": {"author": "Guido van Rossum", "available": True},
        "Data Structures": {"author": "Mark Allen Weiss", "available": True},
        "Algorithms": {"author": "Thomas H. Cormen", "available": True},
        "Operating System Concepts": {"author": "Abraham Silberschatz", "available": True},
        "Computer Networks": {"author": "Andrew S. Tanenbaum", "available": True},
        "Database System Concepts": {"author": "Henry F. Korth", "available": True},
        "Artificial Intelligence": {"author": "Stuart Russell", "available": True},
        "Machine Learning": {"author": "Tom M. Mitchell", "available": True},
        "Clean Code": {"author": "Robert C. Martin", "available": True},
        "The Pragmatic Programmer": {"author": "Andrew Hunt", "available": True}
    }
    
    borrowed_books = {}
    
    while True:
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Display Books")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_book(library)
        elif choice == "2":
            borrow_book(library, borrowed_books)
        elif choice == "3":
            return_book(library, borrowed_books)
        elif choice == "4":
            display_books(library, borrowed_books)
        elif choice == "5":
            print("Exiting Program...")
            break
        else:
            print("Invalid choice!\n")


main()

