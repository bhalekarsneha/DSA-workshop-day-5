#polymorphismm
class Principle:
    def role(self):
        print("i am manageing all the activity of clg")

class Dean:
    def role(self):
        print("demo i am decision taking person")

class Hod:
    def role(self):
        print("hod= i have responsibility to Teacher and Student")

class Faculty:
    def role(self):
        print("Faculty i have to complete syllabus succesfully") 



#========= class declaration complete========
def func(obj):
    obj.role()
campus=[Principle(),Dean(),Hod(),Faculty()]   
for obj in campus: #obj =[0:Principal(),1:Dean(),2:Hod()]  
    func(obj)   # calling fun                       

