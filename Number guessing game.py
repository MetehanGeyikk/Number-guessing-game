import random
x = random.randint(1,100)
while True:
    number = int(input("Enter any number between 1 to 100: "))
    if number > 100 or number < 1:
        print("You entered too high or too low number!")
        continue
    elif number > x:
        print("Too high")
        continue
    elif number < x:
        print("Too low")
        continue
    elif number == x:
        print("Congratulations!")
    con = input("Do you want to continue?(y/n) ")
    if con != "y":
        print("Goodbye!")
        break
    else:
        x = random.randint(1,100)
        continue
