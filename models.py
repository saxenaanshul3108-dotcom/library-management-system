
# Simple classes to represent a Book and a Member in the library

class Book:
    def __init__(self, isbn, title, author, total_copies, available_copies):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = available_copies

    def __str__(self):
        return f"{self.isbn} | {self.title} by {self.author} | {self.available_copies}/{self.total_copies} available"


class Member:
    def __init__(self, member_id, name, email=""):
        self.member_id = member_id
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.member_id} | {self.name} ({self.email})"