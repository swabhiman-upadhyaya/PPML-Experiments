l1 = []
m = int(input("Enter the 1st lower limit: "))
n = int(input("Enter the 2nd upper limit: "))

for i in range(m, n):
    l1.append(i)
print(f"List1: {l1}")

count = 0
sum = 0

for i in l1:
    count += 1
    sum += i

print(f"Sum: {sum}")
print(f"Average: {sum / count}")
print(f"Largest: {max(l1)}")
print(f"Smallest: {min(l1)}")

l2 = []
for i in l1:
    if (i % 3 != 0):
        l2.append(i)
print(f"List2: {l2}")