from my_utils import database

MENU_PROMPT = "\nEnter 'a' to add a new book, 'l' to list all books, 'r' to mark a book as read, " \
                    "'d' to delete a book or 'q' to quit.\nYour choice: "

'''
Enter:
- 'a' to add a new book
- 'l' to list all books
- 'r' to mark a book as read
- 'd' to delete a book
- 'q' to quit
Your choice:'''


def menu():
    user_input = input(MENU_PROMPT)
    while user_input != 'q':
        if user_input in USER_CHOICE:
            user_function = USER_CHOICE[user_input]
            user_function()
        else:
            print('Unknown command. Please try again')

        user_input = input(MENU_PROMPT)


def print_book(book):
    print(f'Book name: {book['name']}')
    print(f'Book Author: {book['author']}')


def prompt_add_book():  # ask for book name and author
    name = input("Enter a book name: ")
    author = input("Enter an author: ")
    database.add_book(name, author)


def list_books():  # show all books in our list
    books = database.read_file('books_json.txt')
    for book in books:
        print(book)


def prompt_read_book():  # ask for book name and author and change to "read" in our list
    name = input("Enter a book name that you've read: ")
    database.read_book(name, )


def prompt_delete_book():  # ask for book name and remove book from list
    name = input("Enter a book name that you want to delete: ")
    database.delete_book(name)


USER_CHOICE = {
    "a": prompt_add_book,
    "l": list_books,
    "r": prompt_read_book,
    "d": prompt_delete_book,
    }

menu()
