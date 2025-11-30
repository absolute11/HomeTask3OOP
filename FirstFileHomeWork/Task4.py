class TArray:
    def __init__(self, size=0, arr=None):
        if arr is not None:
            self.data = list(arr)
            self.n = len(self.data)
        else:
            self.n = size
            self.data = [0] * size

    def input_data(self):
        if self.n == 0:
            print("Массив пустой, размер 0")
            return

        while True:
            print(f"Введите {self.n} целых чисел через пробел:")
            line = input()
            parts = line.split()

            if len(parts) != self.n:
                print("Неверное количество чисел!")
                continue

            try:
                self.data = [int(x) for x in parts]
                break
            except ValueError:
                print("Ошибка: нужно вводить только целые числа!")

    def print(self):
        print("Массив:", self.data)

    def find_max(self):
        if self.n == 0:
            return None
        m = self.data[0]
        for x in self.data[1:]:
            if x > m:
                m = x
        return m

    def find_min(self):
        if self.n == 0:
            return None
        m = self.data[0]
        for x in self.data[1:]:
            if x < m:
                m = x
        return m

    def sort(self):
        self.data.sort()

    def sum_elements(self):
        s = 0
        for x in self.data:
            s += x
        return s

    def __add__(self, value):
        new_list = self.data + [value]
        return TArray(arr=new_list)

    def __mul__(self, number):
        new_list = [x * number for x in self.data]
        return TArray(arr=new_list)


    def __rmul__(self, number):
        return self.__mul__(number)

if __name__ == "__main__":

    a0 = TArray()
    a0.print()

    a1 = TArray(5)
    print("\nВвод массива a1:")
    a1.input_data()
    a1.print()


    a2 = TArray(arr=a1.data)
    print("\nСкопированный массив a2 (из a1):")
    a2.print()


    print("Максимум в a1:", a1.find_max())
    print("Минимум в a1:", a1.find_min())


    print("\nСортировка a1:")
    a1.sort()
    a1.print()

    print("Сумма элементов a1:", a1.sum_elements())


    print("\nДобавим элемент 100 к a1 (создастся новый массив a3):")
    a3 = a1 + 100
    a3.print()

    print("\nУмножим a1 на 2 (получим a4):")
    a4 = a1 * 2
    a4.print()

    print("\nУмножим 3 * a1 (получим a5): ")
    a5 = 3 * a1
    a5.print()