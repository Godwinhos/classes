'''
class RegForm:
    def __init__(self, firstname):
        self.firstname = firstname
joseph = RegForm("joseph")
priint(joseph.firstname)
'''

class RegForm:
    expected_amount = 50000
    #welcome = "welcome to blockfuselabs"
    def __init__(self, firstname,lastname,address,amount):
        self.firstname = firstname
        self.lastname = lastname
        self.address = address
        self.amount_to_pay_student = amount

    def balance(self):
        return self.expected_amount -   self.amount_to_pay_student
    def balance_check(self):
        if self.balance() == 0:
            return f"paid completely"
        else:
            return f"pay up: {self.balance()}"
        
        
       
      #  return f" firstname: {self.firstname}\nlastname: {self.lastname}\naddress:{self.address}\namount: {self.self.amount_to_pay_student}"
joseph = RegForm("joe", "abu", "jos", 30000)
dorcas = RegForm("joe", "abu", "jos", 50000)

print(joseph.firstname,joseph.lastname,joseph.address,joseph.amount_to_pay_student)
print(dorcas.firstname,dorcas.lastname,dorcas.address,dorcas.amount_to_pay_student)
print(dorcas.balance_check())
print(joseph.balance())
