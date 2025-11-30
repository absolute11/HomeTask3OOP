import math

from SecondFileHomeWork.Task1.Circle import Circle


class Sphere(Circle):
    def __init__(self, x, y, r_small, r_big,
                 color="черный", fill_color="нет заливки"):

        super().__init__(x, y, r_big, color, fill_color)
        self.r_small = r_small
        self.r_big = r_big

    def print(self):
        print(f"Сфера: центр = ({self.x}, {self.y}), "
              f"малый радиус = {self.r_small}, большой радиус = {self.r_big}, "
              f"цвет контура = {self.color}, цвет заливки = {self.fill_color}")

    def SetColorC(self, fill_color):

        self.fill_color = fill_color

    def CircleS(self):

        return 4 * math.pi * (self.r_big ** 2)

    def SetRadius(self, new_r_small, new_r_big):
        if not isinstance(new_r_small, (int, float)) or not isinstance(new_r_big, (int, float)):
            print("Ошибка: радиусы должны быть числами")
            return
        if new_r_small <= 0 or new_r_big <= 0:
            print("Ошибка: радиусы должны быть положительными")
            return

        self.r_small = new_r_small
        self.r_big = new_r_big

        self.radius = new_r_big