# WAP to reverse a number using while loop ?

n = int(input("Enter a number: "))
on = n

rev = 0

while (n != 0):
  ld = n % 10
  rev = rev * 10
  rev += ld
  n //= 10

print (f"The reverse of {on} is {rev}")