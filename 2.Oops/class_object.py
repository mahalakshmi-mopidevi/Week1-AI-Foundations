# Class and Object Example

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age :", self.age)

# Create Object
s1 = Student("Gayathri", 22)

# Call Method
s1.display()