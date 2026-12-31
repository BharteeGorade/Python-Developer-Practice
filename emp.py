class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee Name:", self.name)
        print("Salary:", self.salary)

emp = Employee("Bhartee",2000)
emp.display()

# Add a new employee information method
def get_employee_info(self):
    return f"Employee: {self.name}, Salary: {self.salary}"