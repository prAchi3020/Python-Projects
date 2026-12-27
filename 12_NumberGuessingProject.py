from random import randint
logo=r"""
  / _ \_   _  ___  ___ ___  /__   \ |__   ___    /\ \ \_   _ _ __ ___ | |__   ___ _ __ 
 / /_\/ | | |/ _ \/ __/ __|   / /\/ '_ \ / _ \  /  \/ / | | | '_ ` _ \| '_ \ / _ \ '__|
/ /_\\| |_| |  __/\__ \__ \  / /  | | | |  __/ / /\  /| |_| | | | | | | |_) |  __/ |   
\____/ \__,_|\___||___/___/  \/   |_| |_|\___| \_\ \/  \__,_|_| |_| |_|_.__/ \___|_| 
"""
EASY_LEVEL_TURNS=10
HARD_LEVEL_TURNS=5

#function to set difficulty
def set_difficulty():
    level=input("Choose a difficulty. Type 'easy' or 'hard' :")
    if level=="easy":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS

#function to check users' guess against actual answer
def check_answer(user_guess,actual_answer,turns):
    """Checks answer against guess, returns the number of turns remaining."""
    if user_guess > actual_answer:
        print("Too high.")
        return turns - 1
    elif user_guess < actual_answer:
        print("Too low.")
        return turns - 1
    else:
        print(f"You got it! The answer was {actual_answer}")

def game():
    print(logo)
    #choosing a random number between 1 and 100
    print("Welcome to the number guessing game!")
    print("I'm thinking of a number between 1 and 100,")
    answer=randint(1,100)


    turns=set_difficulty()

    # Repeat the guessing functionality if they got it wrong
    guess=0
    while guess !=answer:
        print(f"You have {turns} attempts remaining to guess the number.")
        #let the user guess a number
        guess=int(input("Make a guess: "))
        turns=check_answer(guess,answer,turns)
        if turns == 0:
            print("You've run out of guesses, you lose.")
            return
        elif guess != answer:
            print("Guess again.")

#track the number of turns and reduce by 1 if they get it wrong

game()