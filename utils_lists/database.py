"""
Concerned storing and retrieving books from a list.
"""
books = []


def add_book(name, author):
    books.append({'name': name, 'author': author, 'read': False})


def get_all_books():
    return books


def mark_book_as_read(name):
    for book in books:
        if book['name'] == name:
            book['read'] = True


def delete_book(name):
    global books   # bcs of scope down books is local,
    # so if we want to change global, we must say (if we don't want to create books_new)
    books = [book for book in books if book['name'] != name]


'''
bad practice is to modify a list while you iterate through it, so this:
for book in books:
    if book['name'] == name:
        books.remove(book)
        
so better is to create a new list from old by adding it if not equal to condition 
'''
