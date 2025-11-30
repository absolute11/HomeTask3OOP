class Student:
    def __init__(self, name="Ivan", age=18, groupNumber="10A"):
        self.name = name
        self.age = age
        self.groupNumber = groupNumber


    def getName(self):
        return self.name

    def getAge(self):
        return self.age

    def getGroupNumber(self):
        return self.groupNumber


    def setNameAge(self, newName, newAge):
        self.name = newName
        self.age = newAge

    def setGroupNumber(self, newGroup):
        self.groupNumber = newGroup



if __name__ == "__main__":

    s1 = Student()
    s2 = Student("Anna", 19, "11B")
    s3 = Student("Petr", 20, "9A")
    s4 = Student("Maria", 18, "10C")
    s5 = Student("Dmitry", 21, "12A")

    students = [s1, s2, s3, s4, s5]

    print("Список студентов:")
    for st in students:
        print(st.getName(), st.getAge(), st.getGroupNumber())


    print("\nИзменение данных у 1-го студента...")
    s1.setNameAge("Ilya", 22)
    s1.setGroupNumber("11A")

    print("Новые данные:")
    print(s1.getName(), s1.getAge(), s1.getGroupNumber())