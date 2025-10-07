import random

def numguess():
    num=random.randint(1,15)
    guess=0

    print("Welcome to guess the number game")
    print("Guess a number between 1 to 15")

    while guess !=num:
        guess=int(input("Enter your guess"))

        if guess<num:
            print("Too low")
        elif guess>num:
            print("Too hgh")
        else:
            print("Well done! you guessed the number")

numguess()