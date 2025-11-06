# Testing script for Mini Library Management System
# Developed by Haja 💛

import demo

print("\n===== TESTING MINI LIBRARY MANAGEMENT SYSTEM =====\n")

# Initial display of books
print("1️⃣ Displaying all books initially:")
demo.display_books()

# Add a new book
print("\n2️⃣ Adding a new book:")
demo.books.append({
    "id": len(demo.books) + 1,
    "title": "Learn Data Science",
    "author": "Sarah Lee",
    "genre": "Data",
    "available": True
})
demo.display_books()

# Search for a book
print("\n3️⃣ Searching for 'Python':")
for book in demo.books:
    if "python" in book["title"].lower():
        print(f"Found: {book['title']} by {book['author']}")

# Update a book
print("\n4️⃣ Updating Book ID 2:")
for book in demo.books:
    if book["id"] == 2:
        book["title"] = "Advanced Database Systems"
        book["author"] = "Elmasri & Navathe"
        book["genre"] = "Database"
        print(f"✅ Updated Book ID 2 → {book['title']}")

# Borrow a book
print("\n5️⃣ Borrowing Book ID 1 by Member ID 1:")
demo.borrowed_books.append({"member_id": 1, "book_id": 1})
for book in demo.books:
    if book["id"] == 1:
        book["available"] = False
        print(f"📚 Book '{book['title']}' borrowed by Member ID 1")

# Return a book
print("\n6️⃣ Returning Book ID 1 by Member ID 1:")
for record in demo.borrowed_books:
    if record["member_id"] == 1 and record["book_id"] == 1:
        demo.borrowed_books.remove(record)
        for book in demo.books:
            if book["id"] == 1:
                book["available"] = True
                print(f"✅ Book '{book['title']}' returned successfully!")

# Delete a book
print("\n7️⃣ Deleting Book ID 3:")
for book in demo.books:
    if book["id"] == 3:
        demo.books.remove(book)
        print("🗑️ Book ID 3 deleted successfully!")

# Final display of books
print("\n8️⃣ Final book list after all operations:")
demo.display_books()

print("\n===== TESTING COMPLETE ✅ =====\n")


