# WAP to create a dict, store sample data and then display the key, values of it

dict_person = {
    "name": "Swabhiman", 
    "age": 19,
    "profession": "Ml researcher"
}

print (f"The data of the whole dictionary is:\n {dict_person}")

print (f"The keys of dictionary are: \n{dict_person.keys()}")

print(f"The values of dicitionary are: {dict_person.values()}")

print("\nThe individual items of dictionary are: ")
for key, value in dict_person.items():
    print(f"{key}: {value}")