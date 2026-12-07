class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed == True:
            print(f"You have borrowed {self.title} by {self.author}")
        else:
            print(f"{self.title} is not available for borrowing!")

    def return_book(self):
        if self.is_borrowed == False:
            print(f"You have already returned {self.title} by {self.author}")
        else:
            print(f"{self.title} was not borrowed!")

book_1 = Book("Percy Jackson", "Rick Riordan")
book_2 = Book("Harry Potter", "JK Rowling")
book_3 = Book("Fourth Wing", "Rebbeca Yarros")

book_1.borrow()
book_2.return_book()
book_3.borrow()