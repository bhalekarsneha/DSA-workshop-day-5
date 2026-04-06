#declaring the instance varibale outside the class by using object 
class Student:
    def __init__(self):#constuctor
        self.s_name ="prashant"
        self.s_roll_no = 101   #declare a  instance var inside a constuctor 

    def getdata(self):
        self.s_mb =2828282828282  #declare the instance var inside the instance method

obj = Student()
obj.getdata()
del obj.s_mb     #delete the instance variable using obj
obj.s_branch = 'cs' #adding the instance var inside the instance method
print(obj.__dict__)           
        