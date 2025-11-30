from SecondFileHomeWork.Task2.Book import Book
from SecondFileHomeWork.Task2.PublishingHouse import PublishingHouse

if __name__ == "__main__":
    print("=== Обычная книга ===")
    b = Book("Мастер и Маргарита", "Булгаков", 400)
    b.print()
    print("Цена книги при 2 руб/стр:", b.Price(2))

    b.SetName("Мастер и Маргарита (издание 2024)")
    b.print()

    print("\n=== Книга в издательстве ===")
    pub = PublishingHouse("Преступление и наказание", "Достоевский", 500,
                          print_run=3000, language="русский")
    pub.print()

    page_cost = 1.5
    print(f"Цена одной книги при {page_cost} руб/стр:", pub.Price(page_cost))
    print("Стоимость всего тиража:", pub.PriceAll(page_cost))

    print("\nМеняем тираж и язык")
    pub.SetPr(5000)
    pub.SetLanguage("английский")
    pub.print()
    print("Новая цена всего тиража:", pub.PriceAll(page_cost))