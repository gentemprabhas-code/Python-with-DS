class Student:
    college = "ABC College"   # class variable

    def __init__(self, name, age):
        self.name = name      # instance variable
        self.age = age

    def display(self):        # instance method
        print(f"Name: {self.name}, Age: {self.age}")

    @classmethod
    def show_college(cls):    # class method
        print(f"College: {cls.college}")

    @staticmethod
    def greet():              # static method
        print("Welcome Students!")

# creating objects
s1 = Student("Prabhas", 21)
s2 = Student("Rahul", 22)

# accessing data
print(s1.name)
print(s2.age)

# calling methods
s1.display()
s2.display()

Student.show_college()
Student.greet()