# WAP to test whether is palindrome or not ?

n = int(input("Enter a number: ")) #121
on = n
rev = 0

while (n != 0):
  ld = n % 10
  rev = (rev * 10) + ld
  n //= 10

if (on == rev):
  print(f"{on} is Palindrome")

else:
  print(f"{on} is not Palindrome") 