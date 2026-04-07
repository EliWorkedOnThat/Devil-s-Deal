# Imports
import random
import os
import shutil
from pathlib import Path
from rich import print
from rich.console import Console
from Shop import add_coins, get_coins, show_shop, has_item, consume_item

console = Console()

# Welcome Message
print("[bold magenta]Welcome to Devil's Deal![/bold magenta]")
print("[bold magenta]Today's game will be Blackjack![/bold magenta]")
print("[bold red]I Only Play for Stakes tho...[/bold red]")
print("[bold red]Every time you win, I take a bullet. When my HP hits 0... I'm done.[/bold red]")
print("[bold red]But if I win? You lose something too. Pick a file. It gets deleted. No mercy.[/bold red]")

# Constants
Deck = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "Jack", "Queen", "King", "Ace"] * 4
DEALER_MAX_HP = 100

# Get stake
def get_stake():
    while True:
        path = input("\nEnter the path of the file or folder you want to stake: ").strip()
        p = Path(path)
        if p.exists():
            if p == Path("/") or p == Path("C:\\"):
                print("[bold red]Nice try. Not staking your entire system.[/bold red]")
                continue
            kind = "folder" if p.is_dir() else "file"
            console.print(f"[bold red]You are staking the {kind}: {p}[/bold red]")
            confirm = input("Are you sure? (yes/no): ").lower()
            if confirm == "yes":
                return p
            else:
                print("[white]Pick something else then.[/white]")
        else:
            print("[white]Invalid path. Don't be a coward... add a real file! AGAIN![/white]")

# Delete stake — with Second Chance logic
def delete_stake(path):
    if has_item("Second Chance"):
        print("[bold yellow]You have a Second Chance! Use it to save your file?[/bold yellow]")
        choice = input("Use Second Chance? (yes/no): ").lower()
        if choice == "yes":
            consume_item("Second Chance")
            print("[bold green]Second Chance used! Your file is safe... this time.[/bold green]")
            return

    try:
        if path.is_file():
            path.unlink()
        elif path.is_dir():
            shutil.rmtree(path)
        print(f"[bold red]'{path}' has been deleted. Gone forever.[/bold red]")
    except Exception as e:
        print(f"[bold red]Failed to delete: {e}[/bold red]")

# Draw dealer health bar
def draw_health_bar(hp, max_hp=DEALER_MAX_HP):
    filled = int((hp / max_hp) * 20)
    empty = 20 - filled
    bar = "█" * filled + "░" * empty
    color = "green" if hp > 50 else "yellow" if hp > 20 else "red"
    console.print(f"[cyan]Dealer HP: [{color}]{bar}[/{color}] {hp}/{max_hp}[/cyan]")

# Calculate hand value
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

# Win Conditions
def check_win_conditions(player_hand, dealer_hand):
    player_value = calculate_hand_value(player_hand)
    dealer_value = calculate_hand_value(dealer_hand)

    if player_value > 21:
        print("[bold red]Player busts! Dealer wins.[/bold red]")
        return "dealer"
    elif dealer_value > 21:
        print("[bold green]Dealer busts! Player wins![/bold green]")
        return "player"
    elif player_value > dealer_value:
        print(f"[bold green]Player wins with a hand value of {player_value}![/bold green]")
        return "player"
    elif dealer_value > player_value:
        print(f"[bold red]Dealer wins with a hand value of {dealer_value}.[/bold red]")
        return "dealer"
    else:
        print(f"[bold yellow]It's a tie with a hand value of {player_value}.[/bold yellow]")
        return "tie"

# Shuffle deck
def shuffle_deck(deck):
    random.shuffle(deck)
    print("[white]Deck shuffled.[/white]")
    return deck

# Deal dealer hand
def deal_hand_dealer(deck):
    dealer_hand = []
    for i in range(2):
        card = random.choice(deck)
        dealer_hand.append(card)
        deck.remove(card)
    print(f"[cyan]Dealer's visible card: {dealer_hand[0]}[/cyan]")
    return dealer_hand

# Deal player hand
def deal_hand_player(deck):
    player_hand = []
    for i in range(2):
        card = random.choice(deck)
        player_hand.append(card)
        deck.remove(card)
    print(f"[yellow]Hand dealt (Player): {player_hand}[/yellow]")
    return player_hand

# Dealer plays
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

# Player input
def get_user_input(player_hand, dealer_hand, deck):
    lucky_used = False

    while True:
        print(f"[yellow]Your hand: {player_hand} → value: {calculate_hand_value(player_hand)}[/yellow]")

        # Offer Lucky Charm once per round before first decision
        if not lucky_used and has_item("Lucky Charm"):
            print("[bold yellow]You have a Lucky Charm! Peek at the dealer's hidden card?[/bold yellow]")
            choice = input("Use Lucky Charm? (yes/no): ").lower()
            if choice == "yes":
                consume_item("Lucky Charm")
                lucky_used = True
                print(f"[bold yellow]🍀 Lucky Charm used! Dealer's hidden card is: {dealer_hand[1]}[/bold yellow]")
                print(f"[bold yellow]Dealer's full hand: {dealer_hand} → value: {calculate_hand_value(dealer_hand)}[/bold yellow]")

        user_input = input("Do you want to hit or stand? (h/s): ").lower()

        if user_input == "h":
            card = random.choice(deck)
            player_hand.append(card)
            deck.remove(card)
            print(f"[yellow]You drew: {card}[/yellow]")
            if calculate_hand_value(player_hand) > 21:
                return check_win_conditions(player_hand, dealer_hand)

        elif user_input == "s":
            print(f"[yellow]Player stands with hand: {player_hand}[/yellow]")
            dealer_hand = dealer_play(dealer_hand, deck)
            return check_win_conditions(player_hand, dealer_hand)

        else:
            print("[white]Invalid input. Please enter 'h' to hit or 's' to stand.[/white]")

# Main game
def play_game():
    dealer_hp = DEALER_MAX_HP

    while True:
        try:
            print("\n" + "─" * 40 + "\n")
            draw_health_bar(dealer_hp)
            print(f"[yellow]Coins: {get_coins()}[/yellow]")

            print("1. Play")
            print("2. Visit Devil's Shop")
            choice = input("Choose an option: ")
            if choice == "2":
                show_shop()
                continue      

            stake = get_stake()

            deck = Deck.copy()
            shuffle_deck(deck)

            p_hand = deal_hand_player(deck)
            d_hand = deal_hand_dealer(deck)

            result = get_user_input(p_hand, d_hand, deck)

            if result == "player":
                dealer_hp -= 10
                print(f"[bold green]The dealer takes a bullet! (-10 HP)[/bold green]")
                add_coins(10)
                print(f"[bold yellow]+10 coins earned! Total: {get_coins()} coins[/bold yellow]")
                draw_health_bar(dealer_hp)
                if dealer_hp <= 0:
                    print("\n[bold magenta]The dealer collapses. He's dead. You win... this time.[/bold magenta]")
                    break

            elif result == "dealer":
                print(f"[bold red]The dealer grins. '{stake}' is gone.[/bold red]")
                delete_stake(stake)

            elif result == "tie":
                print("[bold yellow]Nobody wins. The stake is safe... for now.[/bold yellow]")

            console.print("\n[white]Press Enter to continue...[/white]")
            input()

        except KeyboardInterrupt:
            print("\n[white]Running away? Smart.[/white]")
            break

if __name__ == "__main__":
    play_game()