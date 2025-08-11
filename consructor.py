class Student:
    def __init__(self,name,rollno,branch):
        self.rollno = rollno
        self.name = name
        self.brach = branch
        print("constructor called")

    def __del__(self):
        print("distructor called")

s1 = Student("star",1,"EEE")

