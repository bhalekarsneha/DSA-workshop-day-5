#constuctor overriding

class Father:
    def __init__(self):
        print("Fatherr= i am allready at breakfast table")

class Child(Father):
    def __init__(self):
        print("child== i will be late for breakfast")
        super().__init__()
obj = Child()             