class Student:

    def __init__(self, studentId, name, age, gpa):
        self.studentId = studentId
        self.name = name
        self.age = age
        self.gpa = gpa

    def getStudentId(self):
        return self.studentId

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

    def getGpa(self):
        return self.gpa

    def displayInfo(self):
        print("ID:", self.studentId)
        print("Name:", self.name)
        print("Age:", self.age)
        print("GPA:", self.gpa)
