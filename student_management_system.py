print("Student Management System")

class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email          # private (Encapsulation)
        self.age = age
        self.department = department
        self.__marks = 0              # private (Encapsulation)

    def get_email(self):
        return self.__email

    def set_marks(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def display_info(self):
        print("Name:", self.name)
        print("ID:", self.student_id)
        print("Email:", self.__email)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Type:", self.get_student_type())

    def calculate_result(self):
        if self.__marks >= 40:
            return "Pass"
        return "Fail"

    def get_student_type(self):
        return "General Student"

    # Method Overloading using default argument
    def greet(self, message="Hello"):
        print(message, self.name)

    # Method Overloading using *args
    def total_marks(self, *marks):
        return sum(marks)


class UndergraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, semester):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester

    # Method Overriding
    def get_student_type(self):
        return "Undergraduate Student"


class GraduateStudent(Student):
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic

    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"

    # Method Overriding (graduate students need 60 to pass)
    def calculate_result(self):
        if self.get_marks() >= 60:
            return "Pass"
        return "Fail"


# Class & Object
s1 = Student("Karim", "S001", "karim@example.com", 20, "Business")
s2 = UndergraduateStudent("Rahim", "U101", "rahim@example.com", 19, "CSE", 2)
s3 = GraduateStudent("Jobbar", "G201", "jobbar@example.com", 25, "CSE", "AI")

s1.set_marks(50)
s2.set_marks(50)
s3.set_marks(50)

# Polymorphism: same method call, different behavior
for student in [s1, s2, s3]:
    student.display_info()
    print("Result:", student.calculate_result())
    print()

# Method Overloading
s1.greet()
s1.greet("Welcome")
print("Total:", s1.total_marks(10, 20))
print("Total:", s1.total_marks(10, 20, 30))
