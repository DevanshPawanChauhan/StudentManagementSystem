class Student:
    def __init__(self, student_id, name, age, marks, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks
        self.course = course

    def calculate_grade(self):
        avg = sum(self.marks) / len(self.marks)
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        else:
            return "D"

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print("Student Added Successfully\n")

    def view_students(self):
        if not self.students:
            print("No student available\n")
            return

        for student in self.students:
            print(
                f"ID: {student.student_id}, "
                f"Name: {student.name}, "
                f"Course: {student.course}, "
                f"Grade: {student.calculate_grade()}"
            )

manager = StudentManager()
s1 = Student(1, "Dev", 20, [80, 85, 90], "CSE")
manager.add_student(s1)
manager.view_students()