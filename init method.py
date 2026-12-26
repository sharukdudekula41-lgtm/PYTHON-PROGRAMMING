class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

e1 = Employee("John", 30000)
e2 = Employee("David", 40000)

print(e1.name, e1.salary)
print(e2.name, e2.salary)