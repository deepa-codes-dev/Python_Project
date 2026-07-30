import random
ROCK = 'r'
PAPER = 'p'
SCISSORS = 's'

emojis={ROCK: '🗻', PAPER: '📄', SCISSORS: '✂️'}
choices=tuple(emojis.keys())
def get_choice():
    while True:
        a = input("Rock, paper, scissors? (r/p/s): ").lower()
        if a in choices:
            return a
        else:
            print("Invalid choice!")

def get_computer_choice():
    b = random.choice(choices)
    return b

def display_choices(a, b):
    print("You chose:",{emojis[a]})
    print("Computer chose:",{emojis[b]})

def determine_winner(a, b):    
        if a == b:
            print("It's a tie!")
        elif (a == ROCK and b == SCISSORS) or (a == SCISSORS and b == PAPER) or (a == PAPER and b == ROCK):
            print("You win!")
        else:
            print("Computer wins!")

def play_game():
    while True:
        a= get_choice()
        b = get_computer_choice()
        display_choices(a, b)
        determine_winner(a, b)
        v = input("Continue? (y/n): ").lower()
        if v == "n":
            print("Thanks for playing!")
            break
play_game()
