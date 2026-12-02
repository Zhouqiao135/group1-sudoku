class Student:
    def __init__(self,name):
        self.name = name
        self.grade = {}
    def add_grade(self, course, grade):
        self.grade[course] = grade
    def get_grade(self, course):
        if course not in self.grade:
            return "Course not found"
        else:
            return self.grade[course]
    def average_grade(self):
        return sum(self.grade.values())/len(self.grade)
    def remove_grade(self, course):
        if course in self.grade:
            del self.grade[course]

s1 = Student("Alice")

s1.add_grade("Math", 95)
s1.add_grade("Python", 85)
s1.add_grade("Math", 100)

print(s1.grade)
print(s1.get_grade("Math"))
print(s1.average_grade())

s1.remove_grade("Python")
print(s1.grade)