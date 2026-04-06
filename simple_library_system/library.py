from book import Book


class BookNotAvailable(Exception):
    def __init__(self, msg: str):
        super().__init__()
        self.msg = msg


class BookAvailable(Exception):
    def __init__(self, msg: str):
        super().__init__()
        self.msg = msg


class Library:
    def __init__(self):
        self._books: list[Book] = list()

    def _does_library_have_it(self, book_title: str) -> Book | None:
        """
        Checks if the book is available in the library and returns the book is so
        Searches the book by its title
        """
        lowered = book_title.lower()
        for avl_book in self._books:
            if lowered == avl_book.title.lower():
                return avl_book

        return None

    def search(self, book_title: str) -> Book:
        """
        Lets books be searched in the library based on the title
        """

        library_book = self._does_library_have_it(book_title)
        if not library_book:
            raise BookNotAvailable(f"Book: {book_title} not available in the library")

        return library_book

    def issue_book(self, book_title: str):
        "Issue an available book"
        library_book = self._does_library_have_it(book_title)

        if not library_book:
            raise BookNotAvailable(f"Book: {book_title} not available in the library")

        if library_book.is_issued:
            raise BookNotAvailable(f"Book: {book_title} already issued")

        library_book.is_issued = True

    def return_book(self, book_title: str):
        """
        Returns a book to the library
        Checks if the book was available in the library
        """

        library_book = self._does_library_have_it(book_title)

        if not library_book:
            raise BookNotAvailable(f"Book: {book_title} not available in the library")

        if not library_book.is_issued:
            raise BookAvailable(f"Book: {book_title} was never issued")

        library_book.is_issued = False

    def add_new_book(self, book_title: str, book_author: str):
        """
        Adds a new book to the libraries available books
        """
        if self._does_library_have_it(book_title):
            raise BookAvailable(f"Book: {book_title} already in the library")

        new_book = Book(book_title, book_author)

        self._books.append(new_book)

    def all_books(self):
        "Returns all the books in the library"
        return self._books


dummy_books = [
    ("1984", "George Orwell"),
    ("Pride and Prejudice", "jane Austen"),
    ("The Great Gatsby", "F.Scott Fitzgerald"),
    ("War and Peace", "Leo Tolstoy"),
    ("To Kill a Mockingbird", "Haper Lee"),
    ("To Catcher in the Rye", "J.D. Salinger"),
]

library = Library()

for book, author in dummy_books:
    library.add_new_book(book, author)
