def count_digits(n):
    if n == 0:
        return 0
    else:
        return 1 + count_digits(n // 10)

n = int(input("Enter a number: "))

print(f"Number of digits in {n} are: {count_digits(n)}")
