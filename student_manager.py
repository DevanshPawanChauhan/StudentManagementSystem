import json
DATA_FILE="student.json"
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
    
    def to_dict(self):
       return {
        "id": self.student_id,
        "name": self.name,
        "age": self.age,
        "marks": self.marks,
        "course": self.course
     }

    @staticmethod
    def from_dict(data):
      return Student(
        data["id"],
        data["name"],
        data["age"],
        data["marks"],
        data["course"]
     )


class StudentManager:
    def __init__(self):
        self.students = {}
        self.load_from_file()

    def student_exists(self,student_id):
        return student_id in self.students


    def add_student(self, student):
        if self.student_exists(student.student_id):
            print("Student Already Exists\n")
            return
        self.students[student.student_id]=student
        self.save_to_file()
        print("Student Added Successfully\n")

    def view_students(self):
        if not self.students:
            print("No student available\n")
            return

        for student in self.students.values():
            print(f"ID: {student.student_id}, "
                  f"Name: {student.name}, "
                  f"Course: {student.course}, "
                  f"Grade: {student.calculate_grade()}"
            )

    def save_to_file(self):
       data = [s.to_dict() for s in self.students.values()]
       with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    
    def load_from_file(self):
      try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)
            for item in data:
                student=Student.from_dict(item)
                self.students[student.student_id]=student
      except FileNotFoundError:
        pass


manager = StudentManager()
def add_studentui():
    studentid=input("Enter the Studentid")
    name=input("Enter the Name of student")
    age=int(input("Enter Age:"))
    course=input("Enter the name of the course")
    marks=input("Enter the marks seperated by spaces")
    marks_list=list(map(int,marks.split()))
    student=Student(studentid,name,age,marks_list,course)
    manager.add_student(student)

def show_menu():
    print("\n------Student Management System------")
    print("1. Add Student")
    print("2. View Student")
    print("3. Exit")

while True:
    show_menu()
    choice=input("Enter the choice")

    if choice=="1":
        add_studentui()
    elif choice=="2":
        manager.view_students()
    elif choice=="3":
        print("Goodbye")
        break
    else:
        print("Enter a valid choice")