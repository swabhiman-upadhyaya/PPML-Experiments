a = float(input("Enter the co-eff(a): "))
b = float(input("Enter the co-eff(b): "))
c = float(input("Enter the co-eff(c): "))

alpha = (-b + (b**2 - 4 * a * c)) / 2 * a
beta =  (-b - (b**2 - 4 * a * c)) / 2 * a

print(f"The real root of in terms of (-ve) is: {alpha}")
print(f"The real root of in terms of (-ve) is: {beta}")