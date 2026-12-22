# Write a program to create a class Book and perform the following tasks:
# 1. Create an __init__() method with arguments title and author.
# 2. Create an object and pass the book's title and author's name.
# 3. Print both values using the object.

class book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        print("Title:", self.title)
        print("Author:", self.author)


obj1 = book("Hamlet", "Shakspeare")