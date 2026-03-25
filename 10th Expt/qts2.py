class Addition: 
    def add(self, a, b):
        print(f"Addition: {a + b}")

class Subtraction: 
    def sub(self, a, b):
        print(f"Subtraction: {a - b}")

class Multiplication:
    def mul(self, a, b):
        print(f"Multiplication: {a * b}")

class Division:
    def div(self, a, b):
        if (b != 0):
            print(f"Division: {a / b}")
        else:
            print(f"Cannot be divisible by zero")

class Calculator(Addition, Subtraction, Multiplication, Division):
    def res(self, data1, data2):
        self.data1 = data1
        self.data2 = data2

        # self.add(data1, data2)
        # self.sub(data1, data2)
        # self.mul(data1, data2)
        # self.div(data1, data2)

data1 = int(input("Enter Data1: "))
data2 = int(input("Enter Data2: "))

calc = Calculator()
calc.res(data1, data2)

calc.add(data1, data2)
calc.sub(data1, data2)
calc.mul(data1, data2)
calc.div(data1, data2)