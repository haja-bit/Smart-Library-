# demo.py
# Mini Library Management System
# Developed by Haja 💛

# -----------------------------
# Data Structures
# -----------------------------
books = [
    {"id": 1, "title": "Python Basics", "author": "John Doe", "genre": "Programming", "available": True},
    {"id": 2, "title": "Database Systems", "author": "Elmasri & Navathe", "genre": "Database", "available": True},
    {"id": 3, "title": "The Pragmatic Programmer", "author": "Andrew Hunt", "genre": "Software Engineering", "available": True}
]

members = [
    {"id": 1, "name": "Alice Johnson"},
    {"id": 2, "name": "Bob Smith"}
]

borrowed_books = []  # list of dictionaries


# -----------------------------
# Helper Functions
# -----------------------------
def display_books():
    print("\nAvailable Books in Library:")
    for book in books:
        status = "Available" if book["available"] else "Borrowed"
        print(f'ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Genre: {book["genre"]}, Status: {status}')


def add_book():
    print("\n--- Add New Book ---")
    new_id = len(books) + 1
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    genre = input("Enter book genre: ")
    books.append({"id": new_id, "title": title, "author": author, "genre": genre, "available": True})
    print(f'✅ Book "{title}" added successfully!')


def search_book():
    print("\n--- Search Book ---")
    keyword = input("Enter book title or author: ").lower()
    found = False
    for book in books:
        if keyword in book["title"].lower() or keyword in book["author"].lower():
            status = "Available" if book["available"] else "Borrowed"
            print(f'Found → ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Genre: {book["genre"]}, Status: {status}')
            found = True
    if not found:
        print("⚠️ No book found matching your search.")


def update_book():
    print("\n--- Update Book ---")
    try:
        book_id = int(input("Enter book ID to update: "))
        for book in books:
            if book["id"] == book_id:
                book["title"] = input("Enter new title: ")
                book["author"] = input("Enter new author: ")
                book["genre"] = input("Enter new genre: ")
                print("✅ Book updated successfully!")
                return
        print("⚠️ Book not found!")
    except ValueError:
        print("⚠️ Invalid input! Please enter a valid number.")


def delete_book():
    print("\n--- Delete Book ---")
    try:
        book_id = int(input("Enter book ID to delete: "))
        for book in books:
            if book["id"] == book_id:
                books.remove(book)
                print("🗑️ Book deleted successfully!")
                return
        print("⚠️ Book not found!")
    except ValueError:
        print("⚠️ Invalid input!")


def borrow_book():
    print("\n--- Borrow Book ---")
    try:
        member_id = int(input("Enter your member ID: "))
        book_id = int(input("Enter book ID to borrow: "))

        member = next((m for m in members if m["id"] == member_id), None)
        book = next((b for b in books if b["id"] == book_id), None)

        if member and book:
            if book["available"]:
                borrowed_books.append({"member_id": member_id, "book_id": book_id})
                book["available"] = False
                print(f'📚 {member["name"]} borrowed "{book["title"]}" successfully!')
            else:
                print("⚠️ Book is currently borrowed.")
        else:
            print("⚠️ Invalid member or book ID.")
    except ValueError:
        print("⚠️ Invalid input!")


def return_book():
    print("\n--- Return Book ---")
    try:
        member_id = int(input("Enter your member ID: "))
        book_id = int(input("Enter book ID to return: "))

        for record in borrowed_books:
            if record["member_id"] == member_id and record["book_id"] == book_id:
                borrowed_books.remove(record)
                for book in books:
                    if book["id"] == book_id:
                        book["available"] = True
                        print(f'✅ Book "{book["title"]}" returned successfully!')
                        return
        print("⚠️ No matching borrowed record found.")
    except ValueError:
        print("⚠️ Invalid input!")


# -----------------------------
# Main Menu
# -----------------------------
def main():
    while True:
        print("\n====== Mini Library Management System ======")
        print("1. Display All Books")
        print("2. Add New Book")
        print("3. Search Book")
        print("4. Update Book Info")
        print("5. Delete Book")
        print("6. Borrow Book")
        print("7. Return Book")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            display_books()
        elif choice == "2":
            add_book()
        elif choice == "3":
            search_book()
        elif choice == "4":
            update_book()
        elif choice == "5":
            delete_book()
        elif choice == "6":
            borrow_book()
        elif choice == "7":
            return_book()
        elif choice == "8":
            print("👋 Exiting the system... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Please enter a number between 1 and 8.")


# Run the program
if "_name_" == "_main_":
    main()