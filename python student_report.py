class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.marks = {}

    def add_marks(self, subject, score):
        self.marks[subject] = score

    def calculate_total(self):
        return sum(self.marks.values())

    def calculate_grade(self):
        avg = self.calculate_total() / len(self.marks)
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'

    def display(self):
        print(f"\nName: {self.name}")
        print(f"Student ID: {self.student_id}")
        print("Marks:")
        for subject, score in self.marks.items():
            print(f"  {subject}: {score}")
        print(f"Total: {self.calculate_total()}")
        print(f"Grade: {self.calculate_grade()}")


# Main Program
students = []
try:
    num_students = int(input("Enter number of students: "))
except ValueError:
    print("⚠️ Invalid number. Exiting program.")
    exit()

for i in range(num_students):
    name = input("\nEnter student name: ")
    student_id = input("Enter student ID: ")
    s = Student(name, student_id)

    print("Enter 2 subjects and their marks:")
    subject_count = 0
    while subject_count < 2:
        subject = input("Subject name: ")
        while True:
            try:
                marks = int(input(f"Enter marks for {subject}: "))
                s.add_marks(subject, marks)
                subject_count += 1
                break
            except ValueError:
                print("⚠️ Invalid input. Please enter numeric marks (e.g., 90).")

    students.append(s)

print("\n----- Student Grade Report -----")
for stu in students:
    stu.display()
