import random
import art



def game_core(live):

    guess = random.randint(1, 100)
    while live > 0:
        print(f"You have {live} attempts remaining to guess the number.")
        user_guess = int(input("Make a guess: "))
        if user_guess == guess:
            print(f"You got it! The answer was {guess}")
            break
        elif user_guess > guess:
            print("Too high")
            live-=1
        elif user_guess < guess:
            print("Too low")
            live-=1
    if live==0:
        print(f"You run out of guesses! The answer was {guess}")
def game():
    print(art.logo)
    print("Welcome to Number Guessing Game!")
    print("I am thinking of a number between 1 and 100.")
    level = input("Choose a difficulty. Type 'easy' or 'hard': ")
    lives = 0
    if level == 'easy':
        lives = 10
    elif level == 'hard':
        lives = 5

    game_core(lives)

a=True
while a:
    play_game=input("Do you want to play the game.Type 'yes' or 'no'? ")
    if play_game == 'yes':
        print("\n"*20)
        game()
    else:
        a=False
        print("ByeBye!")