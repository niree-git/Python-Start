import random as rm

# LOGIC FOR SETTING LETTERS TO THE CHARECTERS
def selection(alpha):
    match alpha:
        case 'r':
            return "rock"
        case 'p':
            return "paper"
        case 's':
            return "scissor"

def user_input():
    while True:
        letter = input(
            "Enter your choice:\n"
            "r = Rock, p = Paper, s = Scissors\n"
        ).strip().lower()

        if letter in ("r", "s", "p"):
            return letter

        print("Invalid input! Enter only r, s, or p.")

def game_logic(bot_score, user_score):
    beats = {'r':'s', 's':'p', 'p':'r'}

    rounds = int(input("How many rounds do you want to play: "))

    r = 0
    while r != rounds:

        print(f"Round: {r+1}")

        # Players choices
        bot_selection = rm.choice("rps")
        user_selection = user_input()

        if bot_selection == user_selection:
            print(f"Round {r+1} is a tie. Both selected {selection(bot_selection)}")
        elif beats[user_selection] == bot_selection:
            print(f"You won Round {r+1}.\n Computer choice was {selection(bot_selection)} and Your choice was {selection(user_selection)}")
            user_score+=1
        else:
            print(f"You have lost round {r+1}.\n Computer choice was {selection(bot_selection)} and Your choice was {selection(user_selection)}")
            bot_score+=1

        r+=1

    if user_score > bot_score:
        print(f"You Won.\n Your Score {user_score} and Computer Score {bot_score}")
    elif user_score < bot_score:
        print(f"You Lose.\n Your Score {user_score} and Computer Score {bot_score}")
    else:
        print(f"Tie!!.\n Your Score {user_score} and Computer Score {bot_score}")
    



# print(bot_selection)
# print(selection(bot_selection))

game_logic(0,0)
