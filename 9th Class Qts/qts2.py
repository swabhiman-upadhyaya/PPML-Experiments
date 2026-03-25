import random

choice =  random.randint(1, 6)

while (choice <= 6):
    if(choice == 6):
        print("\nGreat you've got 6\n")
        break
    else:
        print(f"Rolled: {choice}")
        print("Try again!")
        choice =  random.randint(1, 6)