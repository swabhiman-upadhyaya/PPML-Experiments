# WAP to create a dictionary and input key and values. Then create another dictonary which collects the 
# values of 1st dictionary as key and key of 1st dict as values and then display both dict ?


first_dict = {}

n = int(input("Enter the number of elements: "))

for i in range(n):
    key = input(f"Enter key {i+1}: ")
    value = input(f"Enter value {i+1}: ")
    first_dict[key] = value

second_dict = {values: key for key, values in first_dict.items()}

print("\nFirst Dictionary:", first_dict)
print("Second Dictionary (after Swapping of key and values): \n", second_dict)


for key, values in first_dict.items():
    print(f"{key}: {values}")