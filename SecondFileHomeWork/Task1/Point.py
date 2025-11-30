
class Point:
    def __init__(self, x, y, color="черный"):
        self.x = x
        self.y = y
        self.color = color

    def print(self):
        print(f"Точка: x = {self.x}, y = {self.y}, цвет = {self.color}")

    def SetColor(self, new_color):
        self.color = new_color

