# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 3 | Question: 3.3
from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        cleaned = isbn.replace("-", "")
        return cleaned.isdigit() and len(cleaned) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = []
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = {}
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn): raise ValueError("Invalid ISBN (use 10 or 13 digits).")
        self.catalog[book.isbn] = book

    def search(self, query):
        q = query.lower()
        return [b for b in self.catalog.values() if q in b.title.lower() or q in b.author.lower()]

    def issue(self, isbn, member):
        book = self.catalog.get(isbn)
        if not book: raise ValueError("Book not found.")
        if not book.available: raise ValueError("Book is currently unavailable.")
        if len(member.borrowed) >= 3: raise ValueError("Borrowing limit reached (3 books).")
        due = date.today() + timedelta(days=self.default_loan_days)
        book.available = False
        member.borrowed.append((isbn, due))
        self.transactions.append(f"{date.today()}: {member.name} borrowed {book.title}; due {due}")

    def return_book(self, isbn, member, return_date=None):
        record = next((r for r in member.borrowed if r[0] == isbn), None)
        if not record: raise ValueError("This member has not borrowed that book.")
        returned = return_date or date.today()
        overdue_days = max(0, (returned - record[1]).days)
        fine = overdue_days * 5
        member.fine_balance += fine
        member.borrowed.remove(record)
        self.catalog[isbn].available = True
        self.transactions.append(f"{returned}: {member.name} returned {self.catalog[isbn].title}; fine Rs.{fine}")

def main():
    library = Library()
    member = Member("M01", "Student")
    library.add_book(Book("1234567890", "Python Basics", "John Smith"))
    library.add_book(Book("9781234567890", "Learning OOP", "A. Kumar"))
    while True:
        print("\n1 Search  2 Issue  3 Return  4 Transactions  0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0": break
            elif choice == "1":
                for book in library.search(input("Title/author: ")):
                    print(book.isbn, book.title, "-", "Available" if book.available else "Issued")
            elif choice == "2":
                library.issue(input("ISBN: ").strip(), member)
                print("Book issued successfully.")
            elif choice == "3":
                library.return_book(input("ISBN: ").strip(), member)
                print("Book returned. Fine balance: Rs.", member.fine_balance)
            elif choice == "4":
                print("\n".join(library.transactions) or "No transactions yet.")
            else: print("Invalid choice.")
        except ValueError as error:
            print("Library error:", error)

if __name__ == "__main__":
    main()
