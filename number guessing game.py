import random
n = random.randrange(1,100)
guess = int(input("Enter any number: "))
while n!= guess:
    if guess>n:
        print("too high")
        guess= int(input("Enter again"))
    elif guess<n:
        print("too low")
        guess=int(input("Enter again: "))
    else:
        break
print("you guess the right")
