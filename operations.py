# operations.py
# Contains all the main library operations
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

borrowed_books = []


# -----------------------------
# Core Functions
# -----------------------------
def display_books():
    print("\nAvailable Books in Library:")
    for book in books:
        status = "Available" if book["available"] else "Borrowed"
        print(f'ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Genre: {book["genre"]}, Status: {status}')


def add_book(title, author, genre):
    new_id = len(books) + 1
    books.append({"id": new_id, "title": title, "author": author, "genre": genre, "available": True})
    print(f'✅ Book "{title}" added successfully!')


def search_book(keyword):
    found_books = []
    for book in books:
        if keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower():
            found_books.append(book)
    if found_books:
        for book in found_books:
            status = "Available" if book["available"] else "Borrowed"
            print(f'Found → ID: {book["id"]}, Title: {book["title"]}, Author: {book["author"]}, Genre: {book["genre"]}, Status: {status}')
    else:
        print("⚠️ No book found matching your search.")


def update_book(book_id, new_title, new_author, new_genre):
    for book in books:
        if book["id"] == book_id:
            book["title"] = new_title
            book["author"] = new_author
            book["genre"] = new_genre
            print("✅ Book updated successfully!")
            return
    print("⚠️ Book not found!")


def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            print("🗑️ Book deleted successfully!")
            return
    print("⚠️ Book not found!")


def borrow_book(member_id, book_id):
    member = next((m for m in members if m["id"] == member_id), None)
    book = next((b for b in books if b["id"] == book_id), None)

    if member and book:
        if book["available"]:
            borrowed_books.append({"member_id": member_id, "book_id": book_id})
            book["available"] = False
            print(f'📚 {member["name"]} borrowed "{book["title"]}" successfully!')
        else:
            print("⚠️ Book is already borrowed.")
    else:
        print("⚠️ Invalid member or book ID.")


def return_book(member_id, book_id):
    for record in borrowed_books:
        if record["member_id"] == member_id and record["book_id"] == book_id:
            borrowed_books.remove(record)
            for book in books:
                if book["id"] == book_id:
                    book["available"] = True
                    print(f'✅ Book "{book["title"]}" returned successfully!')
                    return
    print("⚠️ No matching borrowed record found.")