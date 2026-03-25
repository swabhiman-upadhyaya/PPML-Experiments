def prime(n):
    prime = False
    if (n > 1):
        for i in range (2, n):
            if (n % i != 0):
                prime = True
    if(prime):
        print(f"{n} is prime")
    else:
        print(f"{n} is composite")

n = int(input("Enter a number: "))
prime(n)