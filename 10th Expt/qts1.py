class Employee:
    def __init__(self, empid, name, basic):
        self.empid = empid
        self.name = name
        self.basic = basic
        self.ta = 0
        self.da = 0
    
    def calc(self):
        self.ta = 0.1 * self.basic
        self.da = 0.4 * self.basic
        self.gross_pay = self.basic + self.ta + self.da
    
    def disp(self):
        print(f"Name: {self.name}")
        print(f"Emp id: {self.empid}")
        print(f"Basic Pay: {self.basic}")
        print(f"TA: {self.ta}")
        print(f"DA: {self.da}")
        print(f"Gross Pay: {self.gross_pay}")

empid = int(input("Enter the Emp id: "))
name = input("Enter the name of the Employee: ")
basic = float(input("Enter the basic pay of the employee: "))

emp1 = Employee(empid, name, basic)
emp1.calc()
emp1.disp()