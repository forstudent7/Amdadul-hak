# Program to demonstrate inheritance in OOP
class Father:
    def show_father(self):
        print("This is Father class")

class Son(Father):
    def show_son(self):
        print("This is Son class")

obj = Son()
obj.show_father()
obj.show_son()