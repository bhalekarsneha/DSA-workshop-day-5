
#parameterizeeee constructor
class Hod:
    def __init__(self,name ,age, rollno):  
        self.name=name
        self.age=age
        self.rollno =rollno

    def show(self):
        print("my name is: ",self.name)
        print("my age: ",self.age)
        print("my rollno: ",self.rollno)
obj = Hod('arjun', 45,101)
obj.show()  