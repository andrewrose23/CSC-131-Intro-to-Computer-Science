#This program reads cards and thier values from two separate files into lists, then generates random hands, totals the values and compares to the needed score.
#Runs until the total value of the hand equals the score to win, or the function runs out of avaliable cards.

import random

DECK_EMPTY_MSG = "The deck is empty."
SUM_OF_CARDS_MSG = "The sum of the cards is:"

#Play game function starts the game, deals unique hands, totals and compares to score_to_win, and determines number of cards left.

def play_game(deck, face_values, number_cards_to_deal, score_to_win):

#Initalize lists and variables, set number of cards equal to length of deck.
    
    game_over = False
    number_cards_deck = len(deck)
    cards_in_hand = []
    counter = 0

#While loop that iterates while game_over is False; determines the number of cards to left to deal by comparing to counter.

    while not game_over:

        cards_in_hand = []
        counter = 0

#Randomly deal four cards that are still in the face_values list and that are not already in hand.
        while number_cards_to_deal != counter:
            card = random.randint(0, 51)
            if face_values[card] != None and card not in cards_in_hand:
                cards_in_hand.append(card)
                counter += 1
            else:
                pass

#Calculate the total for each hand.
            
        sum_of_cards = score_hand(face_values, cards_in_hand)

        print_hand(deck, cards_in_hand, sum_of_cards)

#Determine if total equals target score; if it does game over, else set used values to None and reset cards_in_hand.

        if sum_of_cards == score_to_win:
            game_over = True

        else:
            for x in cards_in_hand:
                deck[x] = None
                face_values[x] = None
            cards_in_hand = []

#Determine the number of cards that havent been used in the deck; if the deck is less than the needed amount for a hand (4 cards), game over.

            number_cards_deck = 0
            for count in deck:
                if count is not None:
                    number_cards_deck += 1
            if number_cards_deck < number_cards_to_deal:
                print(DECK_EMPTY_MSG)
                game_over = True
    return


#Adds the face_values of all cards in hand and returns the total.

def score_hand(face_values, cards_in_hand):

    sum_of_cards = 0

    for card in cards_in_hand:
        sum_of_cards += face_values[card]

    return sum_of_cards

#Prints the card label and displays the total value.

def print_hand(deck, cards_in_hand, sum_of_cards):
    if len(deck) > 0:

        for card in range(len(cards_in_hand)):
            print(deck[cards_in_hand[card]])

        print("\n" + SUM_OF_CARDS_MSG, sum_of_cards, "\n")

    return


#Opens text files, reads the lines and appends values to lists; also handles IOErrors.
def make_deck(card_file_name, face_value_file_name):
    try:
        card_file = open(card_file_name, "r")
        value_file = open(face_value_file_name, "r")

    except IOError as err:
        print(f"Could not open files.\n{err}")

        try:
            card_file.close()
            value_file.close()
            
        except NameError:
            pass

        raise IOError(err)

    else:
        deck = []
        face_values = []

#Read each line and store it as an integer.
        for line in card_file:
            deck.append(line.strip())
        for line in value_file:
            face_values.append(int(line.strip()))
            
#Try to close files and filter IOErrors.
        try:
            card_file.close()
            value_file.close()
        except NameError:
            pass

    return (deck, face_values)

#Sets the constants, builds deck, and starts the game with error handeling.

def main():
    NUMBER_CARDS_DEAL = 4
    SCORE_TO_WIN = 24
    CARD_FILE_NAME = "Card_Labels.txt"
    FACE_VALUE_FILE_NAME = "Card_Values.txt"

    try:
        deck, face_values = make_deck(CARD_FILE_NAME, FACE_VALUE_FILE_NAME)

        play_game(deck, face_values, NUMBER_CARDS_DEAL, SCORE_TO_WIN)

    except IOError as err:
        print(err)

    return

#Call main function.

main()
