import random as rm

def selection(alpha):
    match alpha:
        case 'r':
            return "rock"
        case 'p':
            return "paper"
        case 's':
            return "scissor"

bot_selection = rm.choice("rps")
print(bot_selection)
print(selection(bot_selection))

user_selection = input("Enter your choice: r = Rock, p = Paper, s = scissor")

print(selection(user_selection))

if bot_selection == 'r' and user_selection == 's':
    print("You Loss")
elif bot_selection == 's' and user_selection == 'p':
    print("You Loss")
elif bot_selection == 'p' and user_selection == 'r':
    print("You Loss")