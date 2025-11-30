class Soda:
    def __init__(self, add_on=None):

        if isinstance(add_on, str) and add_on.strip() != "":
            self.add_on = add_on
        else:

            self.add_on = None

    def show_my_drink(self):
        if self.add_on is None:
            print("Обычная газировка")
        else:
            print(f"Газировка и {self.add_on}")

if __name__ == "__main__":
    d1 = Soda()
    d2 = Soda("лимон")
    d3 = Soda("вишня")
    d4 = Soda(123)
    d5 = Soda("   ")

    d1.show_my_drink()
    d2.show_my_drink()
    d3.show_my_drink()
    d4.show_my_drink()
    d5.show_my_drink()