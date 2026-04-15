import random


# Cree les cartes (52 - 13 part suits)
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
values = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6,
    '7': 7, '8': 8, '9': 9, '10': 10,
    'J': 11, 'Q': 12, 'K': 13, 'A': 14
    }

#Cree deck
def create_deck():
    return[(value, suit) for value in values.keys() for suit in suits]

#La colour
def get_color(card):
    return 'red' if card[1] in ['Hearts', 'Diamonds'] else 'black'

#This will dispaly the card at hand
def display_card(card):
    return f"{card[0]} of {card[1]}"


def ask_replay():
    while True:
        choice = input("Do you want to play again? (yes/no): ").lower()
        if choice in ["yes", "y"]:
            return True
        elif choice in ["no", "n"]:
            return False
        else:
            print("Please enter yes or no.")


def show_intro():
    print("""
Welcome to Guess4!

You will face 4 challenges:

1. Guess the COLOR (red/black)
2. Guess if next card is HIGHER or LOWER
3. Guess if next card is INSIDE or OUTSIDE range
4. Guess the SUIT

Win all 4 to win the game.

Good luck.
""")

# Jeu pricipale
def play_game():
    deck = create_deck()
    random.shuffle(deck)

    print("Welcome to my game.. Can you beat Guess4?")

#1

    card1 = deck.pop()
    guess = input("Please guess the color of the first card (red/black): ").lower()

    print(f"Card 1: {display_card(card1)}")

    if guess != get_color(card1):
        print(" Wrong! Game over.")
        return

#2

    card2 = deck.pop()
    guess = input("Please guess wether the next card will be higher or lower in value?").lower()

    print(f"Card 2: {display_card(card2)}")

    v1 = values[card1[0]]
    v2 = values[card2[0]]
    print(f"[DEBUG] v1={v1}, v2={v2}, guess={guess}")

    if (guess == "higher" and v2 <= v1) or (guess == "lower" and v2 >= v1):
        print("Wrong! Game over.")
        return


#3

    card3 = deck.pop()
    guess = input("Will the next card be inside or outside? ").lower()

    print(f"Card 3: {display_card(card3)}")

    low = min(v1, v2)
    high = max(v1, v2)
    v3 = values[card3[0]]

    if (guess == "inside" and not (low < v3 < high)) or \
       (guess == "outside" and (low < v3 < high)):
       print("Wrong! Game over!")
       return

#4

    card4 = deck.pop()
    guess = input("Guess the suit (Hearts/Diamonds/Clubs/Spades): ").capitalize()

    print(f"Card 4: {display_card(card4)}")

    if guess != card4[1]:
        print("Wrong! Game over.")
        return

    print("Congratulations! You won!")

# Lancer le jeu
if __name__ == "__main__":
    show_intro()

    while True:
        play_game()
        if not ask_replay():
            print("Thanks for playing!")
            break