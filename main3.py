print("select your ride")
print("1. bike")
print("2. car")

choice = int(input("enter your choice"))
if (choice == 1):
    print("what type of bike")
    print("1. scooter")
    print("2. scooty")
    choice2 = int(input("enter your choice"))
    if (choice2==1):
        print("you have selected a scooter")
    else:
        print("you have selected a scooty")
elif (choice  == 2):
    print("what type of car")
    print("1. SUV")
    print("2. SEDAN")
    choice2 = int(input("enter your choice"))
    if (choice2==1):
        print("you have selected a SUV")
    else:
        print("you have selected a SEDAN")
else:
    print("incorrect input")