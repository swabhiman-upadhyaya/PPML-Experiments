a = float(input("Enter the 1st number: "))
b = float(input("Enter the 2nd number: "))
c = float(input("Enter the 3rd number: "))

if (a > b and a > c):
    print(f"({a}/a) is the greatest one")

elif (b > a and b > c):
    print(f"({b}/b) is the greatest one")

else:
    print(f"({c}/c) is the greatest one")