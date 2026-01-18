class Student:
    def __init__(self,studentid,name,age,marks,course):
        self.studentid=studentid
        self.name=name
        self.age=age
        self.marks=marks
        self.course=course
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