import datetime
import threading
import time
import fine  # Q8: Custom module import


# Q9 (Option A): Custom Exception
class BookUnavailableError(Exception):
    pass


class Book:
    # Q1: Constructor + Q7: datetime module
    def __init__(self, book_id, title):
        self.book_id = book_id
        self.title = title
        self.__copies = 0
        self.added_date = datetime.date.today()

    # Q7: Class Method
    @classmethod
    def library_name(cls):
        print("Central Library")

    # Q2: Display method
    def display(self):
        print(f"Book ID: {self.book_id} | Title: {self.title} | Copies: {self.__copies} | Added: {self.added_date}")

    # Q3: Getter & Setter + Q6: Exception Handling
    def get_copies(self):
        return self.__copies

    def set_copies(self, c):
        if c < 0:
            raise ValueError("Invalid input: Copies cannot be negative!")
        self.__copies = c

    # Q4: Core Business Logic
    def issue_book(self):
        if self.__copies > 0:
            self.__copies -= 1
            print(f"Book '{self.title}' issued. Remaining copies: {self.__copies}")
        else:
            raise BookUnavailableError(f"'{self.title}' is out of stock!")


# Q9 (Option B): Inheritance & Method Overriding
class EBook(Book):
    def display(self):
        print("Format: Digital E-Book")
        super().display()


# Q5: Container Class (Composition)
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, b):
        self.books.append(b)

    def show_books(self):
        print("\n--- Library Catalog ---")
        for b in self.books:
            b.display()


# Q10: Multithreading function using sleep()
def sync_catalog(lib):
    print("\nSyncing library catalog...")
    time.sleep(2)
    lib.show_books()
    print("Catalog sync complete!")


# --- Main Execution ---
if __name__ == "__main__":
    Book.library_name()

    try:
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        copies = int(input("Enter No of Copies: "))

        b1 = Book(book_id, title)
        b1.set_copies(copies)
        b1.issue_book()

        # Demonstrating Q9 Inheritance
        eb1 = EBook(202, "Python Mastery")
        eb1.set_copies(5)

        # Demonstrating Q5 Container Class
        lib = Library()
        lib.add_book(b1)
        lib.add_book(eb1)

        # Demonstrating Q8 Custom Module
        print("Late fine for 4 days:", fine.calfine(4))

        # Demonstrating Q10 Threading with start() and join()
        t = threading.Thread(target=sync_catalog, args=(lib,))
        t.start()
        t.join()

    except ValueError as e:
        print("Value Error:", e)
    except BookUnavailableError as e:
        print("Availability Error:", e)