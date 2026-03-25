s1 = float(input("Enter the marks in subject1: "))
s2 = float(input("Enter the marks of subject2: "))
s3 = float(input("Enter the marks of subject3: "))
s4 = float(input("Enter the marks of subject4: "))
s5 = float(input("Enter the marks of subject5: "))

percentage = ((s1 + s2 + s3 + s4 + s5) / 500) * 100

if (percentage >= 90 and percentage <= 100):
    print(f"Percentage: {percentage} and Grade: O")
elif (percentage >= 80 and percentage < 90):
    print(f"Percentage: {percentage} and Grade: E")
elif (percentage >= 70 and percentage < 80): 
    print(f"Percentage: {percentage} and Grade: A")
elif (percentage >= 60 and percentage < 70): 
    print(f"Percentage: {percentage} and Grade: B")
elif (percentage >= 50 and percentage < 60): 
    print(f"Percentage: {percentage} and Grade: C")
elif (percentage < 50): 
    print(f"Percentage: {percentage} and Grade: F(Fail)")