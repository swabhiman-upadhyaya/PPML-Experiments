# Find the factorial of a number using while loop

num = int(input("Enter a number: "))
i = num
fact = 1

# if (num == 0 or num == 1):
#   print (f"Factorial of {num} is: 1")

while (i > 1):
  fact *= i
  i -= 1

print(f"Factorial of {num} is {fact}")