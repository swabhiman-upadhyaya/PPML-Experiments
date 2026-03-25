def even_odd(n):
    if(n % 2 == 0):
        print(f"{n} is even")
    if(n % 2 != 0):
        print(f"{n} is odd")

n = int(input("Enter a number: "))
even_odd(n)
