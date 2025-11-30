from SecondFileHomeWork.Task2.Book import Book


class PublishingHouse(Book):
    def __init__(self, name, author, pages, print_run, language):

        super().__init__(name, author, pages)
        self.print_run = print_run
        self.language = language

    def print(self):
        print(f"Издательство: \"{self.name}\", автор: {self.author}, "
              f"страниц: {self.pages}, тираж: {self.print_run}, "
              f"язык: {self.language}")

    def SetPr(self, new_print_run):

        if not isinstance(new_print_run, int) or new_print_run <= 0:
            print("Ошибка: тираж должен быть положительным целым числом")
            return
        self.print_run = new_print_run

    def SetLanguage(self, new_language):
        self.language = new_language

    def PriceAll(self, page_cost):

        one_book_price = self.Price(page_cost)
        return one_book_price * self.print_run