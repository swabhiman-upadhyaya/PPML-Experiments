minutes = int(input("Enter the time in minutes: "))
or_minutes = minutes

hour = minutes // 60
minutes = or_minutes - hour * 60

print(f"{or_minutes} = {hour} hour and {minutes} minutes")