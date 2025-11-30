class Rectangle:
    def __init__(self, width, length):
        self.width = width
        self.length = length

    def print(self):
        print(f"Ширина: {self.width}, Длина: {self.length}")

    def PrintP(self):
        return 2 * (self.width + self.length)

    def PrintS(self):
        return self.width * self.length

    def set_length(self, new_len):

        if not isinstance(new_len, (int, float)):
            print("Ошибка: длина должна быть числом")
            return


        if new_len <= 0:
            print("Ошибка: длина должна быть положительной")
            return

        self.length = new_len

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return False

        s1 = self.PrintS()
        s2 = other.PrintS()

        if s1 == s2:
            print("Площади равны")
        else:
            print("Площади НЕ равны")

        return s1 == s2



#r1 = Rectangle(3, 5)
#r2 = Rectangle(2, 7)

#r1.print()
#print("Периметр:", r1.PrintP())
#print("Площадь:", r1.PrintS())

#r1.set_length(10)

#r1 == r2