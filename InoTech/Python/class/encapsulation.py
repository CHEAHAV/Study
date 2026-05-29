class Employee:
    def __init__(self, name, salary, department):
        self.name = name 
        self._department = department 
        self.__salary = salary
    
    # Getter method for private attribute
    def get_salary(self):
        return self.__salary
    
    # Setter method with validation
    def set_salary(self, new_salary):
        if new_salary >= 0:
            self.__salary = new_salary
        else:
            print("Salary cannot be negative")
    
    # Property decorator (Pythonic way)
    @property
    def department(self):
        return self._department
    
    @department.setter
    def department(self, value):
        valid_departments = ["HR", "Engineering", "Sales", "Marketing"]
        if value in valid_departments:
            self._department = value
        else:
            print(f"Invalid department. Must be one of {valid_departments}")

# Using encapsulation
emp = Employee("John", 50000, "Engineering")

# Using getter/setter
print(emp.get_salary())  # 50000
emp.set_salary(55000)

# Using properties (recommended)
print(emp.department)    # Engineering
emp.department = "Sales"
print(emp.department)    # Sales
emp.department = "Invalid"  # Error message