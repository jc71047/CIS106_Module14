# Problem 3

class Student:
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.enrolled_credits = enrolled_credits

        self.tuition_rates = {
            "I": 250,
            "O": 500,
            "X": 800,
            "G": 250
        }

    def compute_tuition(self):
        rate = self.tuition_rates.get(self.district_code, 500)
        tuition = self.enrolled_credits * rate
        return tuition


# Students of each type
student1 = Student("Jones", "Roberts", "I", 12)
student2 = Student("Smith", "Krueger", "O", 12)
student3 = Student("Patel", "Jacobs", "X", 12)
student4 = Student("Johnson", "Conover", "G", 12)

# Display results
students = [student1, student2, student3, student4]

for student in students:
    print("\nStudent:", student.first_name, student.last_name)
    print("District Code:", student.district_code)
    print("Credits:", student.enrolled_credits)
    print("Tuition Owed: $", student.compute_tuition())
