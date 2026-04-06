#constructor overloading=====(only last constrictor consider)
class Arithmatic:
    def __init__(self):
        print("there is no argument")
    def __init__(self,a):
       print("missing one argument")
    def __init__(self,a,b):
        print("missing two argument")

obj = Arithmatic()
obj = Arithmatic(10)
obj = Arithmatic(2,2)