import random

options=["Rock","Paper","Scissors"]
uc=input("Chose Rock,Paper or Scissors:")
cc=random.choice(options)

print("You choose:",uc)
print("Computer Turn:",cc)

if uc==cc:
    print("It is a tie!!!")
elif uc=="Rock" and cc=="Siccors":
    print("Rock smashes scissors! You win!")

elif uc=="Paper" and cc=="Rock":
    print("Paper covers Rock! You win!")

elif uc=="Scissors" and cc=="Paper":
    print("Scissors cuts paper! You win!")
else:
    print("You lose!...")