class Employee:
    def init(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    @classmethod
    def from_string(cls, data):
        name, emp_id, salary = data.split(",")
        return cls(name, emp_id, float(salary))

    def display_employee_info(self):
        print(f"Name: {self.name}")
        print(f"ID: {self.employee_id}")
        print(f"Salary: {self.salary}")
        
emp = Employee.from_string("John Doe,E101,55000")
emp.display_employee_info()