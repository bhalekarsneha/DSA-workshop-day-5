import sys

class CRUD:
    def __init__(self):
        print("Student management system")
        self.studentid=[]
        self.studentname=[]
        self.studentrollno=[]
        self.studentcity=[]

    def addstudent(self):
        self.studentid.append(input("enter student id: "))
        self.studentname.append(input("enter the student name: "))
        self.studentrollno.append(input("enter student rollno: "))
        self.studentcity.append(input("enter student city: "))    




obj = CRUD
obj.addstudent()        
