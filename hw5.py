#1
# class Pet:
#     def __init__(self, name):
#         self.name = name

#     def Sound(self):
#         print("Some sound")

#     def Show(self):
#         print(f"Name: {self.name}")

#     def Type(self):
#         print("Unknown pet")

# class Dog(Pet):
#     def Sound(self):
#         print("Гав")
#     def Type(self):
#         print("Пес")

# class Cat(Pet):
#     def Sound(self):
#         print("Мяу")
#     def Type(self):
#         print("Кiт")

# class Parrot(Pet):
#     def Sound(self):
#         print("Кар")
#     def Type(self):
#         print("Папуга")

# class Hamster(Pet):
#     def Sound(self):
#         print("Пi")
#     def Type(self):
#         print("Хом'як")

# pets:Pet = [Dog("Бобiк"), Cat("Мурка"), Parrot("Кеша"), Hamster("Кеша")]

# for pet in pets:
#     pet.Show()
#     pet.Type()
#     pet.Sound()
#     print(" ")

#2
# class Employer:
#     def Print(self):
#         print("This is Employer class")
# class President(Employer):
#     def Print(self):
#         print("This is President")
# class Manager(Employer):
#     def Print(self):
#         print("This is Manager")
# class Worker(Employer):
#     def Print(self):
#         print("This is Worker")

# empl: Employer = [Employer(), President(), Manager(), Worker()]
# for el in empl:
#     emp.Print()

#3
class Employer:
    def __init__(self, name="NAME", age=0):
        self.name = name
        self.age = age

    def Print(self):
        print("This is Employer class")

    def __str__(self):
        return f"Employer: {self.name}, Age: {self.age}"

    def __int__(self):
        return self.age

class President(Employer):
    def Print(self):
        print(f"President: {self.name}, Age: {self.age}")

    def __str__(self):
        return f"President {self.name}, Age {self.age}"

class Manager(Employer):
    def Print(self):
        print(f"Manager: {self.name}, Age: {self.age}")

    def __str__(self):
        return f"Manager {self.name}, Age {self.age}"

class Worker(Employer):
    def Print(self):
        print(f"Worker: {self.name}, Age: {self.age}")

    def __str__(self):
        return f"Worker {self.name}, Age {self.age}"

emp = President("Mark", 41)
print(emp) 
print(int(emp))
emp.Print()