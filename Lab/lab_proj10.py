class Student:
    count = 1 

    def __init__(self, name):
        # 1. Store the student's name in an instance variable.
        self.name = name
        # 2. Create an empty list to store grades.
        self.grades = []
        # 3. Use count to create a unique student_id (Format: S001).
        # 4. Increase count by 1 for the next student.
        self.student_id = f"S{Student.count:03d}"
        Student.count += 1

    def add_grade(self, grade):
        # Add the grade only when it is between 0 and 100.
        # Print "Invalid grade. Must be between 0 and 100.\n" for invalid grades.
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            print("Invalid grade. Must be between 0 and 100.\n")


    def get_average(self):
        # Return "No grades available." if the grades list is empty.
        # Otherwise, return the average rounded to 2 decimal places.
        if len(self.grades) == 0:
            return "No grades available."

        average = sum(self.grades) / len(self.grades)
        return round(average, 2)

    def get_letter_grade(self):
        # Return "No letter grade available." if the grades list is empty.
        # Otherwise, use get_average() and return:
        # 90–100 -> "A"
        # 80–89  -> "B"
        # 70–79  -> "C"
        
        if len(self.grades) == 0:
            return "No letter grade available."

        average = self.get_average()

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def print_report(self):
        # Print the student report using get_average() and get_letter_grade().
        # Format:
        # --- Student Report ---
        # ID: S001
        # Name: Alice
        # Grades: [95, 88, 76]
        # Average: 86.33
        # Letter Grade: B
        # -----------------------
        print("--- Student Report ---")
        print(f"ID: {self.student_id}")
        print(f"Name:{self.name}")
        print(f"Grades:{self.grades}")
        print(f"Average: {self.get_average()}")
        print(f"Letter Grade: {self.get_letter_grade()}")
        print("----------------------")


# ---------------- Main Function ----------------
# DO NOT MODIFY
def main():
    # Create two students
    s1 = Student("Alice")
    s2 = Student("Brian")

    # Add valid grades for Alice
    s1.add_grade(95)
    s1.add_grade(88)
    s1.add_grade(76)

    # Attempt invalid grade
    s1.add_grade(-5)

    # Add valid grades for Brian
    s2.add_grade(100)
    s2.add_grade(92)
    s2.add_grade(85)

    # Attempt invalid grade
    s2.add_grade(120)

    # Print reports
    s1.print_report()
    s2.print_report()


# run main
if __name__ == "__main__":
    main()
