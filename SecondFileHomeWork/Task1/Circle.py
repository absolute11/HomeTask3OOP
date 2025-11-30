import math

from SecondFileHomeWork.Task1.Point import Point


class Circle(Point):
    def __init__(self, x, y, radius, color="черный", fill_color="нет заливки"):

        super().__init__(x, y, color)
        self.radius = radius
        self.fill_color = fill_color

    def print(self):
        print(f"Круг: центр = ({self.x}, {self.y}), "
              f"радиус = {self.radius}, цвет контура = {self.color}, "
              f"цвет заливки = {self.fill_color}")

    def SetColorC(self, fill_color):
        self.fill_color = fill_color

    def CircleS(self):
        return math.pi * self.radius ** 2

    def SetRadius(self, new_radius):
        if not isinstance(new_radius, (int, float)):
            print("Ошибка: радиус должен быть числом")
            return
        if new_radius <= 0:
            print("Ошибка: радиус должен быть положительным")
            return
        self.radius = new_radius