str = input("Enter a String to check whether it is palindrome or not: ")
or_str = str
str = str.lower()
rev_str = str[::-1]

if (str == rev_str):
    print(f"{or_str} is Palindrome")
else:
    print(f"{or_str} is not Palindrome")