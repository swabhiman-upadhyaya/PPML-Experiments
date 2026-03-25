# WAP to create a list which contains some group of firuit name. Dispplay the elements of list from last index
# to 1st index(reversly) and also show the length of each element ?

fname_list = ["Apple", "Banana", "Cherry", "Grapes", "Mango"]

rev_list = list(fname_list[::-1])
print(rev_list)

for i in rev_list:
    print(f"{i}_length: {len(i)}")
