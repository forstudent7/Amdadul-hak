class Student:
    def __init__(self, name):
        self.__name = name

    def show(self):
        print("Student Name:", self.__name)


class Teacher:
    def show(self):
        print("Teacher is teaching")


s = Student("Rahul")
t = Teacher()

s.show()
t.show()