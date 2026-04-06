#Imports
import random
from rich import print
from rich.console import Console

console = Console()

#Welcome Message
print("[bold magenta]Welcome to Devil's Deal![/bold magenta]")

#Constants
Deck = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "Jack", "Queen", "King", "Ace"] * 4

#Functions

#Calculate the value of a hand (Ace = 11, reduced to 1 if bust)
def calculate_hand_value(hand):
    value = 0
    aces = 0
    for card in hand:
        if isinstance(card, int):
            value += card
        elif card in ["Jack", "Queen", "King"]:
            value += 10
        elif card == "Ace":
            value += 11
            aces += 1

    while value > 21 and aces > 0:
        value -= 10
        aces -= 1

    return value

#Win Conditions
def check_win_conditions(player_hand, dealer_hand):
    player_value = calculate_hand_value(player_hand)
    dealer_value = calculate_hand_value(dealer_hand)

    if player_value > 21:
        print("[bold red]Player busts! Dealer wins.[/bold red]")
    elif dealer_value > 21:
        print("[bold green]Dealer busts! Player wins![/bold green]")
    elif player_value > dealer_value:
        print(f"[bold green]Player wins with a hand value of {player_value}![/bold green]")
    elif dealer_value > player_value:
        print(f"[bold red]Dealer wins with a hand value of {dealer_value}.[/bold red]")
    else:
        print(f"[bold yellow]It's a tie with a hand value of {player_value}.[/bold yellow]")

#Function to shuffle the deck
def shuffle_deck(deck):
    random.shuffle(deck)
    print("[white]Deck shuffled.[/white]")
    return deck

#Function to deal a hand of two cards for dealer
def deal_hand_dealer(deck):
    dealer_hand = []
    for i in range(2):
        card = random.choice(deck)
        dealer_hand.append(card)
        deck.remove(card)
    print(f"[cyan]Dealer's visible card: {dealer_hand[0]}[/cyan]")
    return dealer_hand

#Function to deal a hand of two cards for player
def deal_hand_player(deck):
    player_hand = []
    for i in range(2):
        card = random.choice(deck)
        player_hand.append(card)
        deck.remove(card)
    print(f"[yellow]Hand dealt (Player): {player_hand}[/yellow]")
    return player_hand

#Dealer plays — hits until 17 or higher (standard blackjack rule)
def dealer_play(dealer_hand, deck):
    print(f"\n[cyan]Dealer's full hand: {dealer_hand} → value: {calculate_hand_value(dealer_hand)}[/cyan]")
    while calculate_hand_value(dealer_hand) < 17:
        card = random.choice(deck)
        dealer_hand.append(card)
        deck.remove(card)
        print(f"[cyan]Dealer hits: {card} → hand value: {calculate_hand_value(dealer_hand)}[/cyan]")
    if calculate_hand_value(dealer_hand) <= 21:
        print(f"[cyan]Dealer stands with hand: {dealer_hand}[/cyan]")
    return dealer_hand

#Let user decide to hit or stand
def get_user_input(player_hand, dealer_hand, deck):
    while True:
        print(f"[yellow]Your hand: {player_hand} → value: {calculate_hand_value(player_hand)}[/yellow]")
        user_input = input("Do you want to hit or stand? (h/s): ").lower()

        if user_input == "h":
            card = random.choice(deck)
            player_hand.append(card)
            deck.remove(card)
            print(f"[yellow]You drew: {card}[/yellow]")
            if calculate_hand_value(player_hand) > 21:
                check_win_conditions(player_hand, dealer_hand)
                break

        elif user_input == "s":
            print(f"[yellow]Player stands with hand: {player_hand}[/yellow]")
            dealer_hand = dealer_play(dealer_hand, deck)
            check_win_conditions(player_hand, dealer_hand)
            break

        else:
            print("[white]Invalid input. Please enter 'h' to hit or 's' to stand.[/white]")

#Main game
def play_game():
    while True:
        try:
            deck = Deck.copy()
            shuffle_deck(deck)

            p_hand = deal_hand_player(deck)
            d_hand = deal_hand_dealer(deck)

            get_user_input(p_hand, d_hand, deck)

            console.print("\n[white]Press Enter to play again...[/white]")
            input()
            print("\n" + "─" * 40 + "\n")

        except KeyboardInterrupt:
            print("\n[white]Thanks for playing! Goodbye![/white]")
            break

if __name__ == "__main__":
    play_game()