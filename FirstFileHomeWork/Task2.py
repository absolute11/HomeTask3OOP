import random


class IntList:
    def __init__(self, size):
        self.size = size
        self.data = [0] * size

    def InputData(self):
        while True:
            print(f"Введите {self.size} целых чисел через пробел:")
            line = input()
            parts = line.split()

            if len(parts) != self.size:
                print("Количество чисел не совпадает с размером списка!")
                continue

            try:
                self.data = [int(x) for x in parts]
                break
            except ValueError:
                print("Ошибка: нужно вводить только целые числа!")

    def InputDataRandom(self):
        self.data = [random.randint(-10, 10) for _ in range(self.size)]

    def print(self):
        print("Список:", self.data)

    def FindValue(self, value):
        indexes = []
        for i, x in enumerate(self.data):
            if x == value:
                indexes.append(i)
        return indexes

    def DelValue(self, value):
        new_data = []
        for x in self.data:
            if x != value:
                new_data.append(x)
        self.data = new_data
        self.size = len(self.data)

    def FindMax(self):
        if self.size == 0:
            return None
        max_val = self.data[0]
        for x in self.data[1:]:
            if x > max_val:
                max_val = x
        return max_val

    def __add__(self, other):
        if not isinstance(other, IntList):
            raise TypeError("Можно складывать только с другим IntList")

        if self.size != other.size:
            raise ValueError("Списки должны быть одинаковой длины")

        result = IntList(self.size)
        result.data = [self.data[i] + other.data[i] for i in range(self.size)]
        return result

if __name__ == "__main__":

    lst1 = IntList(5)
    lst2 = IntList(5)

    print("=== Ввод первого списка вручную ===")
    lst1.InputData()
    lst1.print()

    print("=== Заполнение второго списка случайно ===")
    lst2.InputDataRandom()
    lst2.print()


    value = int(input("Какое значение искать в первом списке? "))
    idxs = lst1.FindValue(value)
    print("Индексы найденных элементов:", idxs)


    del_val = int(input("Какое значение удалить из первого списка? "))
    lst1.DelValue(del_val)
    print("После удаления:")
    lst1.print()


    print("Максимум во втором списке:", lst2.FindMax())


    try:
        lst3 = lst1 + lst2
        print("Результат сложения двух списков:")
        lst3.print()
    except Exception as e:
        print("Ошибка при сложении списков:", e)