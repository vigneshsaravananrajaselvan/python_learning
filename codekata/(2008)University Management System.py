class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def displayProfile(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
class Faculty(Person):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department
    def displayProfile(self):
        super().displayProfile()
        print(f"Department: {self.department}")
class Professor(Faculty):
    def __init__(self, name, age, department, researchArea):
        super().__init__(name, age, department)
        self.researchArea = researchArea
    def displayProfile(self):
        super().displayProfile()
        print(f"Research Area: {self.researchArea}")
name = input()
age = int(input())
department = input()
researchArea = input()
prof = Professor(name, age, department, researchArea)
prof.displayProfile()