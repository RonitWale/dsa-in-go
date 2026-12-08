'''
Class is a defintion or entity which is created once and used thousands time, it is blueprint of an Object
Every data structure in python is a class
Class is instanciated as objects and objects have attributes and methods
'''

class student:
    # attributes
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade # self means points to itself
        print("Object Created Successfully")
        print(f"Here is the id of self : {id(self)}")

    # methods
    def introduce(self):
        print(f"Hi, my name is {self.name} & I'm in class {self.grade}")

student_1 = student("Ronit", 3)
print(f"Here is the memory location of the object: {id(student_1)}")
student_1.introduce()


class Car: 
    # class attribute: Which is ame across all class
    wheels = 4

    def __init__(self, brand):
        self.brand = brand

car_1 = Car("Toyota")
Car.wheels = 8
car_2 = Car("Suzuki")

print(car_1.wheels, car_2.wheels)

'''
Magic methods are special built-in methods in python that start and end 
with double underscores(____) They are also known as dunder methods
These methods are automatically called during specific operations like creating an object, printing it, adding two objs and comparing them
'''
class Money:
    def __init__(self, amount):
        self.amount = amount
    def __add__(self, other):
        return Money(self.amount + other.amount)
    def __str__(self):
        return f"$ {self.amount}"

m1 = Money(1000)
m2 = Money(1200)

print(m1 + m2)
