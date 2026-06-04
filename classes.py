class Student:
    def __init__(self,name,student_no,course):
        self.name = name
        self.student_no = student_no
        self.course = course

    def study(self,unit):
        print("{self.name} studies")
    def sleeps(self,time):
        print("{self.name} sleeps")
    def eats(self,food):
        print("{self.name} eats")
    def get_details(self):
        print("User details")
        print("Name:{self.name} - Student_No:{self.student_no} - Course:{self.course}")
        print("-------------------------")


student1 = Student("Jack","S0101","computer science")
print(type(student1))
print(student1)
student1.get_details()
student1.study("Web Development")
student1.sleeps("10pm")
student1.eats("apples")

student2= Student("Jane","S102","Data Science")
print(type(student2))
student2.get_details()
student2.study("Algrothims and data structure")
student2.sleeps("9pm")
student2.eats("passions")



