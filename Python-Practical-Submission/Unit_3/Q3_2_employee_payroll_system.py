# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 3 | Question: 3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<8} {self.name:<18} {self.department:<15} {self.calculate_salary():>10.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = map(float, (hra, da, bonus))

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = float(hourly_rate), float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = float(stipend), float(attendance_factor)

    def calculate_salary(self):
        factor = max(0, min(1, self.attendance_factor))
        return self.stipend * factor

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav", "IT", 30000, 6000, 3000, 2500),
        PartTimeEmployee("E102", "Diya", "Support", 250, 60),
        Intern("E103", "Kabir", "Research", 12000, 0.90),
    ]
    print("MONTHLY PAYROLL REPORT")
    print(f"{'ID':<8} {'NAME':<18} {'DEPARTMENT':<15} {'SALARY':>10}")
    print("-" * 55)
    for employee in employees:
        print(employee.display_info())
    print("-" * 55)
    print(f"Total monthly expenditure: Rs. {sum(e.calculate_salary() for e in employees):.2f}")

if __name__ == "__main__":
    main()
