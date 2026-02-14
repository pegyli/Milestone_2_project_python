"""
This is mu not good solution.
I mixed all up...didn't use just lists, or jus files, ot just json
....bhaaaaaaa

"""
import json

books = []


def save_to_file(book, filename):
    with open(filename, 'w') as f:
        json.dump([book], f, indent=4)


def read_file(filename):
    global books
    with open(filename, 'r') as f:
        books = json.load(f)


def add_book(name, author):
    books.append({'name': name, 'author': author, 'read': False})
    save_to_file({'name': name, 'author': author, 'read': False}, 'books_json.txt')


def delete_book(name):
    global books
    books = [book for book in books if book['name'] != name]


def read_book(name):
    # books = read_book('books_json.txt')
    global books
    for book in books:
        if book['name'] == name:
            book['read'] = True
