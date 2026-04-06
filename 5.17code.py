# method over ridding

class Rbi:
    def home_loan(self):
        print("Home Loan=7.5")
    def carLoan(self):
        print("car Loan 8%")

class Sbi(Rbi):
    def home_loan(self):
        print("Sbi provide home loan=6.5")

obj=Sbi()
obj.home_loan()


#using super method we can access parent class and child class