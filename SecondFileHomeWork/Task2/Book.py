class Book:
    def __init__(self, name, author, pages):
        self.name = name
        self.author = author
        self.pages = pages

    def print(self):
        print(f"Книга: \"{self.name}\", автор: {self.author}, страниц: {self.pages}")

    def SetName(self, new_name):
        self.name = new_name

    def Price(self, page_cost):
        return self.pages * page_cost