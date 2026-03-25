l1 = []
m = int(input("Enter lower limit: "))
n = int(input("Enter upper limit: "))

for num in range(m, n):
    if (num > 1):
        (f"Prime numbers are:")
        for i in range(2, num):
            if (num % i != 0):
                print(f"{num}", end=" ")