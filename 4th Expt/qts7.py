n = int(input("Enter the number of terms: "))

a = 1
b = 1
sums = 0

print (f"Series...")
print(a, b, end=' ')


while (sums < n):
  sums = a + b
  a = b
  b = sums
  print (sums, end=' ')



# n = int(input("Enter limit: "))
# a, b = 0, 1
# print("Series...")
# while a <= n:
#     print(a, end=' ')
#     a, b = b, a + b