# #static variable (only one memory)
# class New:
#     a = 10

class New:
    a = 10
    def _init_(self):
        self.name="Sejal"   #instance var
Obj1 = New()
Obj2 = New()
Obj3 = New()

print(Obj1.a)
print(Obj2.a)
print(Obj3.a)

New.a= 40
print(Obj1.a)
print(Obj2.a)
print(Obj3.a)