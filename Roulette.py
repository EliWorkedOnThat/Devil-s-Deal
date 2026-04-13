# Imports
import random
import shutil
import time
from pathlib import Path
from rich import print
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from Shop import add_coins, get_coins, show_shop, has_item, consume_item

console = Console()

# Welcome Message
print("[bold magenta]Welcome to Devil's Deal![/bold magenta]")
print("[bold magenta]Today's game will be Roulette![/bold magenta]")
print("[bold red]I Only Play for Stakes tho...[/bold red]")
print("[bold red]Every time you win, I take a bullet. When my HP hits 0... I'm done.[/bold red]")
print("[bold red]But if I win? You lose something too. Pick files. They get deleted. No mercy.[/bold red]")

# Constants
#a file is worth 5 chips/damage, if the player wins, consider the real stakes of a roulette game
#1:1 -> 10 damage (Black/Red, Even/Odd, High/Low)
#2:1 -> 20 damage (1-12/13-24/25-36)
#35:1 -> 180 damage, but i'll max to always leave one hp, unless the dealer already with less than half health
#Not all possible bets are being implemented to not croud the terminal too much
BLACKS = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
REDS = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
DEALER_MAX_HP = 100

# Draw dealer health bar
def draw_health_bar(hp, max_hp=DEALER_MAX_HP):
    filled = int((hp / max_hp) * 20)
    empty = 20 - filled
    bar = "█" * filled + "░" * empty
    color = "green" if hp > 50 else "yellow" if hp > 20 else "red"
    console.print(f"[cyan]Dealer HP: [{color}]{bar}[/{color}] {hp}/{max_hp}[/cyan]")

# Suspense effect
def suspense(duration=2, steps=4):
    delay = duration / steps
    for _ in range(steps):
        print("[white].[/white]", end="", flush=True)
        time.sleep(delay)
    print()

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
        print(f"[bold red]{path} — deleted.[/bold red]")
    except Exception as e:
        print(f"[bold red]Error deleting {path}: {e}[/bold red]")

def show_betting_menu():

    # Table with yellow borders
    table = Table(
        title="[bold yellow]ROULETTE BETTING OPTIONS[/]",
        show_header=True,
        header_style="bold yellow",
        border_style="yellow",
        expand=True
    )

    # Declaration of columns
    table.add_column("Bet Type", style="cyan", justify="left")
    table.add_column("Options / Range", style="white")

    # 1. Colors
    table.add_row("Colors (1)", "Red, Black, Green (0)")
    
    # 2. Even/Odd
    table.add_row("Even / Odd (2)", "Even or Odd numbers")
    
    # 3. Big or Small
    table.add_row("High / Low (3)", "Low (1-18) or High (19-36)")
    
    # 4. Dozens
    table.add_row("Dozens (4)", "1st (1-12), 2nd (13-24), 3rd (25-36)")
    
    # 5. Single number
    table.add_row("Straight Up (5)", "Any single number from 0 to 36")

    # 0. Exit
    table.add_row("", "")
    table.add_row("Exit (0)", "")

    console.print(table)

def check_winner(winner_number, color, bet_data):
    """
    Validates if the player won based on the roulette result and their bet data.
    Returns True if it's a win, False otherwise.
    """
    bet_type = bet_data["type"]
    bet_value = bet_data["value"]

    # Roulette Color Mapping

    # 1. Colors (Red/Black/Green)
    if bet_type == 1:
        return bet_value == color

    # 2. Even / Odd (0 is a loss for both)
    elif bet_type == 2:
        if winner_number == 0:
            return False
        is_even = winner_number % 2 == 0
        return (bet_value == "even" and is_even) or (bet_value == "odd" and not is_even)

    # 3. High / Low (0 is a loss for both)
    elif bet_type == 3:
        if winner_number == 0:
            return False
        is_low = 1 <= winner_number <= 18
        return (bet_value == "low" and is_low) or (bet_value == "high" and not is_low)

    # 4. Dozens (1: 1-12, 2: 13-24, 3: 25-36)
    elif bet_type == 4:
        if winner_number == 0:
            return False
        winning_dozen = ((winner_number - 1) // 12) + 1
        return bet_value == winning_dozen

    # 5. Straight Up (Specific Number)
    elif bet_type == 5:
        return winner_number == bet_value

    return False

def spin_roulette(dealer_hp):
    # the actual game, receives the bet input from the user, spins the roulette and returns the game state(damge done or loss)
    # asks for bet, checks if bet is valid
    show_betting_menu()
    # validation loop for the main bet category
    while True:
        try:
            choice = console.input("[bold yellow]Choose a bet category (0-5): [/bold yellow]")
            choice = int(choice)
            if 0 <= choice <= 5:
                break
            console.print("Please enter a number between 0 and 5.")
        except ValueError:
            console.print("Invalid input. Please enter an integer.")

    if choice == 0:
        console.print("[yellow]Exiting game...[/yellow]")
        return None

    bet_data = {"type": choice, "value": None}

    # handling sub-options for each bet type
    if choice == 1: # Colors
        while True:
            val = console.input("[cyan]Choose color (red/black/green): [/cyan]").lower()
            if val in ["red", "black", "green"]:
                bet_data["value"] = val
                break
            console.print("Invalid color!")

    elif choice == 2: # Even/Odd
        while True:
            val = console.input("[cyan]Choose (even/odd): [/cyan]").lower()
            if val in ["even", "odd"]:
                bet_data["value"] = val
                break
            console.print("Invalid option!")

    elif choice == 3: # High/Low
        while True:
            val = console.input("[cyan]Choose (low/high): [/cyan]").lower()
            if val in ["low", "high"]:
                bet_data["value"] = val
                break
            console.print("Invalid option!")

    elif choice == 4: # Dozens
        while True:
            try:
                val = int(console.input("[cyan]Choose dozen (1, 2, or 3): [/cyan]"))
                if 1 <= val <= 3:
                    bet_data["value"] = val
                    break
                console.print("Enter 1, 2 or 3.")
            except ValueError:
                console.print("Enter a number.")

    elif choice == 5: # Straight Up
        while True:
            try:
                val = int(console.input("[cyan]Choose a number (0-36): [/cyan]"))
                if 0 <= val <= 36:
                    bet_data["value"] = val
                    break
                console.print("Number must be between 0 and 36.")
            except ValueError:
                console.print("Enter a valid number.")

    # declaration of the roulette styles
    styles = ["bold white on red", "bold white on black", "bold white on green"]
    
    # random winning number
    number = random.randint(0, 36)
    if number in BLACKS:
        color_roulette = styles[1]
        color= "black"
    elif number in REDS:
        color_roulette = styles[0]
        color= "red"
    else:
        color_roulette = styles[2]
        color= "green"
    
    # Start of the animation
    print("[bold red]Let it roll![/bold red]")

    # Animation with many fake random numbers, but at the end, stops with the random real number
    with Live(console=console, refresh_per_second=15) as live:
        for i in range(35):
            # only visually changes the color and number
            num_fake = random.randint(0, 36)
            if num_fake in BLACKS:
                color_fake = styles[1]
            elif num_fake in REDS:
                color_fake = styles[0]
            else:
                color_fake = styles[2]
            
            # updates the animation frame with the fake numbers
            live.update(
                Panel(
                    f"[{color_fake}]  {num_fake:02d}  [/{color_fake}]",
                    title="[bold yellow]SPINNING[/]",
                    border_style="yellow",
                    expand=False
                )
            )
            # slows the roulette down
            time.sleep(0.05 + (i**2 / 1500))

        # final real number
        live.update(
            Panel(
                f"[{color_roulette}]  {number:02d}  [/{color_roulette}]",
                title="[bold yellow]WINNER[/]",
                border_style="bright_yellow",
                expand=False
            )
        )

    # finished the animation, checks if the player wins and return the results
    # declare damages
    damages = [10, 10, 10, 20, "maxi"]

    # check if the player wins, if so, give the dealer damage and grants the player coins
    if check_winner(number, color, bet_data):
        if bet_data["value"] == "green":
            damage = "maxi"
        else:
            damage = damages[choice-1]
        if damage != "maxi":
            dealer_hp -= damage
            add_coins(damage)
            print(f"\n[bold green]🔫 BANG! Dealer got hit! -{damage} HP[/bold green]")
        else:
            if dealer_hp < 50:
                print(f"\n[bold green]🔫 BANG! Dealer got hit! Critical Damage! -{dealer_hp} HP[/bold green]")
                dealer_hp = 0
                add_coins(dealer_hp)
            else:
                print(f"\n[bold green]🔫 BANG! Dealer got hit! Critical Damage! -{dealer_hp-1} HP[/bold green]")
                dealer_hp = 1
                add_coins(dealer_hp-1)
    else:
        return "pdead"
    
    return dealer_hp

# Main game loop
def play_game():
    dealer_hp = DEALER_MAX_HP

    while True:
        try:
            print("\n" + "─" * 40 + "\n")
            draw_health_bar(dealer_hp)
            print(f"[yellow]Coins: {get_coins()}[/yellow]")

            # Shop option before each round
            print("1. Play")
            print("2. Visit Devil's Shop")
            choice = input("Choose an option: ")
            if choice == "2":
                show_shop()
                continue
            
            stake = get_stake()

            dealer_hp = spin_roulette(dealer_hp)
            if dealer_hp == "pdead":
                print(f"\n[bold red]The dealer laughs, you lost! your stakes are gone.[/bold red]")
                delete_stake(stake)
                break

            if dealer_hp < 1:
                print("\n[bold magenta]The dealer collapses. He's dead. You win... this time.[/bold magenta]")
                break

            print("\n[white]Press Enter to continue...[/white]")
            input()

        except KeyboardInterrupt:
            print("\n[white]Walking away? Smart.[/white]")
            break


if __name__ == "__main__":
    play_game()