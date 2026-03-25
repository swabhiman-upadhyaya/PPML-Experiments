# QAP to input a sentence. Store each word as element into a list1. Now display the element of list along with
# it's index(using enumerate()). Create another list list2 having elements as a series of numbers. Now use zip()
# combine the elements of both list to create a 3rd list List3 and then display it ?


sentence = input("Enter a sentence: ")

list1 = sentence.split()

print("\nElements of list1 with their indices:")
for index, word in enumerate(list1):
    print(f"Index-{index}: {word}")

list2 = list(range(1, len(list1) + 1))

list3 = list(zip(list1, list2))

print("\nCombined List3 (Word, Number):")
print(list3)
