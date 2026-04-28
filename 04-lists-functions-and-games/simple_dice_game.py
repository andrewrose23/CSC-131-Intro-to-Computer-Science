#Simple Dice Game

import random
player_number = 0
computer_number = 0
count = 1



number_of_rounds = int(input("Enter the number of round for the game to run: "))



def get_random():
    dice_roll = random.randint(1, 10)
    return dice_roll
    

def compare_numbers(player_number, computer_number):
    player_total = 50
    computer_total = 50
    
    if computer_number > player_number:
        player_total -= computer_number
        print(f"\t Computer wins!, Player lost {computer_number} points.")

    elif player_number > computer_number:
        computer_total -= player_number
        print(f"\t Player wins!, Computer lost {player_number} points.")

    else:
        print("\t Tie, no points were lost. ")
    print()
    print(f"\t Player currently has a score of {player_total} point(s). \n\t Computer currently has a score of {computer_total} point(s).")
    
        
for number in range(0, number_of_rounds):
    print(f"Round #{count}")
    input("\t Press <Enter> key to roll players dice. ")
    player_number = get_random()
    print(f"\t Player rolls a {player_number}.")

    input("\t Press <Enter> key to roll Computers dice. ")
    computer_number = get_random()
    print(f"\t Computer rolls a {computer_number}.")

    
    compare_numbers(player_number, computer_number)
    count += 1
