# WAP to test whether a given number is prime or not.

n = int(input("Enter a number: "))
i = 2
is_prime = True
while (i < n):        # while (i <= n/2):
  if (n % i == 0):
    is_prime = False
    break
  i += 1

if (n == 0 or n == 1):
  print(f"{n} is neither prime nor composite")
elif (is_prime):
  print(f"{n} is Prime")  
else:
  print(f"{n} is not Prime")