correct_pin = "1234"

attempts = 4
while(attempts >= 1):
    attempts -= 1 
    if(attempts < 4):
        n = print("Enter your pin: ")
        if(n == correct_pin):
            print("Access granted")
        else:
            print(f"Wrong pin {attempts} attempts left")
    else:
        print("Account blocked")
        break
    