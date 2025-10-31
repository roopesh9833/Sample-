import random

print("wellcome to the game you have to enter any number from \n form 1 to 10 ")
Users = int(input("Enter your number "))
CPU = random.randint(1,10)
if Users > 10 or Users < 1:
    print("Invalid Input ")
    exit()
if Users > CPU:
    print("Too High! Try a lower number.")
elif Users < CPU:
    print("Too low! Try a higher number")
elif Users == CPU:
    print("Congratulations! You guessed the number correctly!")
# else:
#     print ("your number is valid ")
