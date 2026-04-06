# #function/method overloading
# #in python method overloading is not possible
# #if we declare multiple methods with same name and
# #different number of argument then python  will always consider only

# class Arithmatic:
#     def add(self,a):
#         print(a)
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)

# obj = Arithmatic()
# obj.add(10)
# obj.add(10,20)
# # obj.add(1,2,3)

class Arithmatic:
    def add(self, a=None, b=None, c=None):
        if a!=None and b!=None:
            print(a+b)
        elif a!=None and b!=None and c!=None:
            print(a+b+c)
        else:
            print("enter atleast two argument")
obj = Arithmatic()
obj.add(10)
obj.add(10,20)
obj.add(1,2,3)            
