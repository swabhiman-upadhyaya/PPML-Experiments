# WAP to input data for int, string, float, Boolean, complex and display their data types.

integer = int(input("Enter a value for int: "))
string = input("Enter a string: ")
float = float(input("Enter a value for float: "))
boolean = bool(input("Enter a boolean (True / False): "))
complex_val = complex(input("Enter a complex number: "))

int_dt= type(integer)
string_dt = type(string)
float_dt = type(float)
boolean_dt = type(boolean)
complex_dt = type(complex_val)

print (f"The datatype of the {integer} is: {int_dt}")
print (f"The datatype of the {string} is: {string_dt}")
print (f"The datatype of the {float} is: {float_dt}")
print (f"The datatype of the {boolean} is: {boolean_dt}")
print (f"The datatype of the {complex_val} is: {complex_dt}")