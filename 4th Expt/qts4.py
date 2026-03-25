# WAP to find the sum of digit of a (+ve) integer

n = int(input("Enter a (+ve) integer: ")) # 123
on = n

i = 0
sum = 0

while (n != 0):
  last_digit = n % 10
  sum += last_digit
  n //= 10

print(f"Sum of {on} is: {sum}")