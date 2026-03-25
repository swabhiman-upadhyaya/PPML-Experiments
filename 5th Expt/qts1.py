# a = 1
# b = 1

# print (f"Fibonacci Series...")
# print(a, b, end=' ')

# sum = 0
# while(sum < 1000):
#     sum = a + b
#     a = b
#     b = sum
#     print (sum, end=' ')
    
#     if(sum % 2 == 0):
#         print(f"\nEven numbers in the series are: {sum}")


a = 0
b = 1
sum_even = 0

for i in range (1000):
    if a > 1000:
        break
    print(a, end=" ")
    if a % 2 == 0:
        sum_even += a
    c = a + b
    a = b
    b = c

print(f"\nSum of even terms = {sum_even}")