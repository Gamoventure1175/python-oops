from sys import exit
from library import library, BookAvailable, BookNotAvailable


class Menu:
    def __init__(self):
        self.library = library
        self.choices = {
            "1": self.show_all_books,
            "2": self.return_book,
            "3": self.isssue_book,
            "4": self.request_new_book,
            "5": self.search_book,
            "6": self.quit,
        }

    def show_options(self):
        print(
            """
1: show all books
2: return a book
3: borrow a book
4: request a new book
5: search a book by title
6: quit       
              """
        )

    def run(self):
        while True:
            self.show_options()
            choice = input("Enter a choice: ")
            action = self.choices.get(choice)

            if not action:
                print("Please enter a valid choice")

            action()

    def return_book(self):
        try:
            book_title = input("Enter book's title you want to return: ")
            library.return_book(book_title)
        except BookNotAvailable as e:
            print(e.msg)
        except BookAvailable as e:
            print(e.msg)

    def isssue_book(self):
        try:
            book_title = input("Enter book's title you want to borrow: ")
            library.issue_book(book_title)
        except BookNotAvailable as e:
            print(e.msg)

    def show_all_books(self):
        for book in library.all_books():
            print(book)

    def request_new_book(self):
        try:
            book_title = input(
                "Enter book's title: ",
            )
            book_author = input("Enter book's author: ")
            library.add_new_book(book_title, book_author)
        except BookAvailable as e:
            print(e.msg)

    def search_book(self):
        try:
            title = input("Enter book's title: ")
            library.search(title)
        except BookNotAvailable as e:
            print(e.msg)

    def quit(self):
        print("Thank you for coming to the library")
        exit(0)


if __name__ == "__main__":
    Menu().run()
