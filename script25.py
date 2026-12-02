class Student:
    def __init__(self,name):
        self.name = name
        self.courses = set()
    def add_course(self,course):
        self.courses.add(course)
    def drop_course(self,course):
        self.courses.discard(course)


s1 = Student("Alice")
s1.add_course("Math")
s1.add_course("Physics")
s1.add_course("Math")  # 重复添加会被自动忽略

s2 = Student("Bob")
s2.add_course("Physics")
s2.add_course("Chemistry")

print(s1.courses)  # 输出: {'Math', 'Physics'}