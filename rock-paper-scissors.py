import random

def get_choices():
    options = ['rock', 'paper', 'scissors']
    
    while True:
        player_choice = input("Enter your move(rock, paper, or scissors?): ").lower()
        
        if player_choice in options:
            break
        else:
            print("Invalid input. Please enter 'rock', 'paper', or 'scissors'.")

    computer_choice = random.choice(options)
    
    choices = {'user': player_choice, 'comp': computer_choice}
    return choices

def determine_winner(choices):
    player = choices['user']
    computer = choices['comp']
    
    print(f" You chose {player} and the computer chose {computer}. ")
    
    if player == computer:
        return "It's a tie!", "tie"
    elif ((player == 'rock' and computer == 'scissors') or 
         (player == 'paper' and computer == 'rock') or 
         (player == 'scissors' and computer == 'paper')):
        return " Yayy you win!", "win"
    else:
        return "Oh no! You lose.", "lose"

def ask_to_play_again(result):
    if result == "win" or result == "tie":
        ask = "Wanna play again? (yes/no): "
    else:
        ask = "Want a rematch? (yes/no): "
        
    while True:
        play_again = input(ask).lower()
        if play_again == "yes":
            return True
        elif play_again == "no":
            return False
        else:
            print(" Please enter 'yes' or 'no'.")

def play_game():
    game_on = True
    print("\n--- Welcome to Rock, Paper, Scissors! ---\n")

    while game_on:
        choices = get_choices()
        
        result_message, result = determine_winner(choices)
        print(result_message)
        
        game_on = ask_to_play_again(result)

    print("\n--- Thanks for playing! Nice having you here! ---\n")

play_game()