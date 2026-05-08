# Problem 1

class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def display_employee(self):
        print("Employee:", self.first_name, self.last_name)
        print("Salary: $", self.salary)

    def compute_bonus(self, bonus_rate):
        bonus = self.salary * bonus_rate
        return bonus


# Create object
emp1 = Employee("Henderson", "Lovelace", 60000)

# Display employee info
emp1.display_employee()

# Enter bonus rate
rate = float(input("Enter bonus rate as decimal: "))

# Compute and display bonus
bonus_amount = emp1.compute_bonus(rate)

print("Bonus Amount: $", bonus_amount)
