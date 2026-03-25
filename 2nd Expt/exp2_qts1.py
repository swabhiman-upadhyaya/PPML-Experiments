# Display simple interest and compound interest *?

p = int(input("Enter the principal value (to find simple interest): "))
t = int(input("Enter the year (to find simple interest): "))
r = int(input("Enter the rate of interest (to find simple interest): "))
r = r / 100

SI = (p * t * r) / 100
print (f"The simple interest is: {SI}\n")

# FOR COMPOUNT INTEREST:

a = int(input("Enter the money after time 'T' (to find compound interest): "))
p = int(input("Enter the principal value (to find compound interest): "))
r = int(input("Enter the rate of interest (to find compound interest): "))
r = r / 100
n = int(input("Enter the year (to find compound interest): "))

CI = p * (1 + (r / n)) ** (n * t)

print (f"The compund interest is: {CI}")