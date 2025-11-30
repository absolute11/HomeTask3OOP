class Bus:
    def __init__(self, capacity, maxSpeed):
        self.capacity = capacity
        self.maxSpeed = maxSpeed
        self.speed = 0
        self.passengers = []
        self.seats = {i: None for i in range(1, capacity + 1)}
        self.hasEmptySeats = True

    def _update_empty_seats(self):

        self.hasEmptySeats = len(self.passengers) < self.capacity

    def print_info(self):

        print(f"Скорость: {self.speed}")
        print(f"Максимальная скорость: {self.maxSpeed}")
        print(f"Пассажиров: {len(self.passengers)} / {self.capacity}")
        print("Пассажиры:", self.passengers)
        print("Свободные места есть?" , self.hasEmptySeats)
        print("Места:", self.seats)


    def board(self, name):
        if not self.hasEmptySeats:
            print(f"Нет свободных мест для {name}")
            return False

        for seat, person in self.seats.items():
            if person is None:
                self.seats[seat] = name
                self.passengers.append(name)
                self._update_empty_seats()
                print(f"{name} сел(а) на место {seat}")
                return True


        self._update_empty_seats()
        return False

    def board_many(self, names):

        for n in names:
            self.board(n)

    def disembark(self, name):

        if name not in self.passengers:
            print(f"Пассажир {name} не найден в автобусе")
            return False

        self.passengers.remove(name)


        for seat, person in self.seats.items():
            if person == name:
                self.seats[seat] = None
                break

        self._update_empty_seats()
        print(f"{name} вышел(вышла) из автобуса")
        return True

    def disembark_many(self, names):

        for n in names:
            self.disembark(n)


    def increase_speed(self, delta):

        self.speed += delta
        if self.speed > self.maxSpeed:
            self.speed = self.maxSpeed
            print("Достигнута максимальная скорость!")
        print("Текущая скорость:", self.speed)

    def decrease_speed(self, delta):

        self.speed -= delta
        if self.speed < 0:
            self.speed = 0
        print("Текущая скорость:", self.speed)



    def __contains__(self, name):

        return name in self.passengers

    def __iadd__(self, names):
        if isinstance(names, str):
            self.board(names)
        else:
            try:
                for n in names:
                    self.board(n)
            except TypeError:
                self.board(names)
        return self

    def __isub__(self, names):
        if isinstance(names, str):
            self.disembark(names)
        else:
            try:
                for n in names:
                    self.disembark(n)
            except TypeError:
                self.disembark(names)
        return self

if __name__ == "__main__":
    bus = Bus(capacity=3, maxSpeed=90)

    print("=== Пустой автобус ===")
    bus.print_info()

    print("\n=== Посадка пассажиров через методы ===")
    bus.board("Иванов")
    bus.board_many(["Петров", "Сидоров"])
    bus.print_info()

    print("\nПытаемся посадить ещё одного (Смирнов):")
    bus.board("Смирнов") 

    print("\nПроверка оператора 'in':")
    print("Иванов в автобусе?", "Иванов" in bus)
    print("Смирнов в автобусе?", "Смирнов" in bus)

    print("\n=== Посадка через '+=' ===")
    bus2 = Bus(capacity=5, maxSpeed=100)
    bus2 += "Кузнецов"
    bus2 += ["Фёдоров", "Алексеев"]
    bus2.print_info()

    print("\n=== Высадка через '-=' ===")
    bus2 -= "Фёдоров"
    bus2 -= ["Кузнецов", "НеСуществует"]
    bus2.print_info()

    print("\n=== Изменение скорости ===")
    bus2.increase_speed(50)
    bus2.increase_speed(70)
    bus2.decrease_speed(30)
    bus2.decrease_speed(100)