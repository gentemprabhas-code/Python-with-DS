class Student:                         #class creation
    def __init__(self, name, age):     #constructor runs automatically when object created
        self.name = name               #Assigning values
        self.age = age
s1 = Student("prabhas", 21)            #creating object
print("Name:", s1.name)
print("Age:", s1.age)

