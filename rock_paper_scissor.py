import random 

plays = ["rock", "paper", "scissor"]
win_rules = {
    "rock": "scissor",
    "paper": "rock",
    "scissor": "paper"
}
user_score = 0
comp_score = 0
i = 0
print()
print("This is a game of ROCK PAPER SCISSOR")
print("You have 3 chances.")
print()

while (i<3):
    user_inpt = input("Enter your play: Rock/Paper/Scissor or Stop - ").lower()
    

    if user_inpt == "stop":
        break

    if user_inpt not in plays:
        print("Invalid input")

    comp_inpt = random.choice(plays)

    print("The computer played:", comp_inpt)
    print("The player played:", user_inpt)

    if user_inpt == comp_inpt:
        print("It's a tie")
    elif (win_rules[user_inpt] == comp_inpt):
        print("You WIN!!!")
        user_score += 1

    else:
        print("You LOSE!!!")
        comp_score +=1

    i += 1
    print()


print("Your Points:", user_score)
print("Computer Points:", comp_score)

print()
if (comp_score < user_score ):
    print("You are the ultimate CHAMPION")

elif (comp_score == user_score == 0):
    print("No Score No Winner")

else:
    print("You are the ultimate LOSER")