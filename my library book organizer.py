
books = ["Matilda", "The Jungle Book", "Charlotte's Web", "Holes"]
print("Books:", len(books), books)
print("First:", books[0], "| Last:", books[-1]) 
books.append("Wonder")
books.pop(1)  # Remove "The Jungle Book"
books.sort()
print("sorted:", sorted(books))

shelves = ["C1", "H2", "M1", "W3"]

shelf_of = dict(zip(books, shelves))
print("Shelf map:", shelf_of)


def where_is(book):
    """Return the shelf code, or a message if the library does not have the book."""
    return shelf_of.get(book, "Not in this library")


for title in ["Holes", "Dune"]:                             
    print(title, "->", where_is(title))

librarian = {"name":'Ms.paula', 'desk':'Reading Room', 'books_today':4}
print("Librarian:", librarian)





