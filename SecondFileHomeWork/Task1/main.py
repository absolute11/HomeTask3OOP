from SecondFileHomeWork.Task1.Point import Point
from SecondFileHomeWork.Task1.Circle import Circle
from SecondFileHomeWork.Task1.Sphere import Sphere

if __name__ == "__main__":
    p = Point(1, 2)
    p.print()
    p.SetColor("зеленый")
    p.print()

    print("\n=== Круг ===")
    c = Circle(0, 0, 5, color="красный")
    c.print()
    print("Площадь круга:", c.CircleS())
    c.SetColorC("синий")
    c.SetRadius(10)
    c.print()

    print("\n=== Сфера ===")
    s = Sphere(0, 0, 3, 7, color="фиолетовый", fill_color="желтый")
    s.print()
    print("Площадь сферы:", s.CircleS())
    s.SetColorC("оранжевый")
    s.SetRadius(2, 5)
    s.print()