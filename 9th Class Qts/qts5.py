# WAP ot enter 2 numbers and swap them using bitwise operators ?

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))

a = a ^ b
b = a ^ b
a = a ^ b
print("After convesion the value of a:", a)
print("After convesion the value of b:", b)