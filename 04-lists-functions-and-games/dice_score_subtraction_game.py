#Dice game that allows player to pick number of rounds, then roll dice subtracting from the total competing against the computer.

import random


#Lable varibles

DICE_MIN_NUM = 1
DICE_MAX_NUM = 6
START_SCORE = 50
MIN_ROUNDS = 1
MAX_ROUNDS = 10

#Main function that calls greeting, boolean for game restarts, records number of rounds user wants to play, and calls the game.

def main():
    display_greeting()

    restart_game = True

#While loop runs until user doesnt run it again.

    while restart_game:
        print()
        round_number = int(input(f"Enter the number of rounds in the game. ({MIN_ROUNDS}-{MAX_ROUNDS}): "))

#Cals the game, returns true or false value for restarting loop.
        restart_game = play_game(round_number)
        

    return

#Explains rules to players.

def display_greeting():

    print("\nThis is a game of chance where the player and the computer")
    print("\teach roll a single die one time per round.")
    print("\nThe one with the lower number shown on their dice loses")
    print("\tthe number shown on the other's dice.")
    print("\nIf the numbers shown on each dice are the same,")
    print("\tno points are lost by either the player or the computer.")
    print("\nThe goal is to lose the fewest number of points possible")
    print("\tbefore the game ends.")

    return

#Game function, starts both totals to "50".)

def play_game(num_rounds):
    player_total = START_SCORE
    computer_total = START_SCORE

    round_count = 1

#Goes through each round generating points, deciding victories, and subtracting points, until number of rounds chosen is met.
    
    while round_count <= num_rounds:

        print(f"\nRound #{round_count}.")
        print()

        input("\tPress <Enter> key to roll player's dice.")

#Generates random number in range of the min number and the max number.
        
        player_number = random.randint(DICE_MIN_NUM, DICE_MAX_NUM)
        print(f"\n\tPlayer rolls a {player_number}.")
        print()

        input("\tPress <Enter> key to roll computer's dice.")
        computer_number = random.randint(DICE_MIN_NUM, DICE_MAX_NUM)
        print(f"\n\tComputer rolls a {computer_number}.")
        print()

#Determines winner and subtracts losers score.

        if computer_number > player_number:
            player_total -= computer_number
            print(f"\tThe player loses {computer_number} point(s).")
            print()

        elif player_number > computer_number:
            computer_total -= player_number
            print(f"\tThe computer loses {player_number} point(s).")
            print()


        else:
            print("\tThe player and the computer have tied.")
            print()

        print(f"\tThe player currently has a score of {player_total} point(s). \n\tThe computer currently has a score of {computer_total} point(s).")

        round_count += 1

        print()

#Determines loser and winner for the entire game.

    if player_total > computer_total:
        print(f"After {round_count} round(s), the player wins.")
    elif computer_total > player_total:
        print(f"After {round_count} round(s), the computer wins.")
    else: print(f"After {round_count} round(s), the player and the computer have tied.")

    print()
    print(f"\tThe player's final score is {player_total} point(s).")
    print(f"\tThe computer's final score is {computer_total} point(s).")

#Prompts user to play again, if "y" it will return True to main and game will restart.

    again = input("\nWould you like to play another game? (Y/y or N/n): ")

    if again.lower() == "y":
        return True
    else: return False

#Calls main function.
    
main()
