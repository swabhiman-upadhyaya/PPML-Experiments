# WAP to find the GCD of two numbers ?

n1 = int(input("Enter 1st number: "))
n2 = int(input("Enter 2nd number: "))
n3 = int(input("Enter 3rd number: "))

i = 1
gcd = 1

while (i <= min(n1,n2,n3)):
  if(n1 % i == 0 and n2 % i == 0 and n3 % i == 0):
    gcd = i
  i += 1

print(f"GCD of {n1}, {n2} and {n3} = {gcd}")