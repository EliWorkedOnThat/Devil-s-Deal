# Imports
import random
import shutil
import time
from pathlib import Path
from rich import print
from rich.console import Console
from Shop import add_coins, get_coins, show_shop, has_item, consume_item

console = Console()

# Welcome Message
print("[bold magenta]Welcome to Devil's Deal![/bold magenta]")
print("[bold magenta]Today's game will be Hell's Dice![/bold magenta]")
print("[bold red]I Only Play for Stakes tho...[/bold red]")
print("[bold red]Every time you win, I take a bullet. When my HP hits 0... I'm done.[/bold red]")
print("[bold red]But if I win? You lose something too. Pick files. They get deleted. No mercy.[/bold red]")

# Constants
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
            if p == Path("/") or str(p).upper() == "C:\\":
                print("[bold red]Nice try. Not staking your entire system.[/bold red]")
                continue

            kind = "folder" if p.is_dir() else "file"
            console.print(f"[bold red]You are staking the {kind}: {p}[/bold red]")

            confirm = input("Are you sure? (yes/no): ").lower()
            if confirm == "yes":
                return p
        else:
            print("[white]Invalid path. Try again.[/white]")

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

# Dice roll with suspense
def roll_dice(num=2, owner="Player", loaded=False):
    print(f"[white]{owner} is rolling the dice[/white]", end="")
    suspense()

    rolls = [random.randint(1, 6) for _ in range(num)]

    if loaded:
        rolls[0] = 6  # one die guaranteed 6
        print("[bold yellow]🎲 Loaded Dice activated! One die is fixed at 6![/bold yellow]")

    total = sum(rolls)

    print(f"[yellow]{owner} rolled: {rolls} → Total: {total}[/yellow]")
    return rolls, total

# Play one round
def play_round(dealer_hp):
    stake = get_stake()

    print("\n[cyan]The dice feel heavy...[/cyan]")
    time.sleep(1)

    # Check for loaded dice before player rolls
    use_loaded = False
    if has_item("Loaded Dice"):
        print("[bold yellow]You have Loaded Dice! Use them this round?[/bold yellow]")
        choice = input("Use Loaded Dice? (yes/no): ").lower()
        if choice == "yes":
            consume_item("Loaded Dice")
            use_loaded = True

    # Player roll
    player_rolls, player_total = roll_dice(owner="Player", loaded=use_loaded)

    # Player reroll — can't reroll if loaded dice were used
    if not use_loaded:
        reroll = input("Do you want to reroll once? (yes/no): ").lower()
        if reroll == "yes":
            print("\n[yellow]You take a deep breath and roll again...[/yellow]")
            player_rolls, player_total = roll_dice(owner="Player")

    # Dealer roll
    print("\n[cyan]Dealer picks up the dice...[/cyan]")
    time.sleep(1)
    dealer_rolls, dealer_total = roll_dice(owner="Dealer")

    # Dealer AI reroll
    if dealer_total < 7:
        print("[cyan]Dealer smirks and rolls again...[/cyan]")
        time.sleep(1)
        dealer_rolls, dealer_total = roll_dice(owner="Dealer")

    # Critical check
    player_critical = sorted(player_rolls) == [6, 6]
    dealer_critical = sorted(dealer_rolls) == [6, 6]

    print(f"\n[white]Player: {player_total} vs Dealer: {dealer_total}[/white]")

    # Outcome
    if player_critical:
        print("[bold green]💥 CRITICAL HIT! Double six! Massive damage![/bold green]")
        dealer_hp -= 30
        add_coins(30)
        print(f"[bold yellow]+30 coins earned! Total: {get_coins()} coins[/bold yellow]")

    elif dealer_critical:
        print("[bold red]💀 Dealer hits CRITICAL! You lose everything![/bold red]")
        delete_stake(stake)

    elif player_total > dealer_total:
        print("[bold green]You win! Dealer takes damage.[/bold green]")
        dealer_hp -= 10
        add_coins(10)
        print(f"[bold yellow]+10 coins earned! Total: {get_coins()} coins[/bold yellow]")

    elif dealer_total > player_total:
        print("[bold red]Dealer wins. Your stake is gone.[/bold red]")
        delete_stake(stake)

    else:
        print("[bold yellow]Tie. Nobody loses anything.[/bold yellow]")

    return dealer_hp

# Main loop
def play_game():
    dealer_hp = DEALER_MAX_HP

    while True:
        try:
            print("\n" + "─" * 40 + "\n")
            draw_health_bar(dealer_hp)
            print(f"[yellow]Coins: {get_coins()}[/yellow]")

            shop_choice = input("Open shop before playing? (yes/no): ").lower()
            if shop_choice == "yes":
                show_shop()

            dealer_hp = play_round(dealer_hp)

            if dealer_hp <= 0:
                print("\n[bold magenta]The dealer is dead. You win... this time.[/bold magenta]")
                break

            input("\n[white]Press Enter to continue...[/white]")

        except KeyboardInterrupt:
            print("\n[white]Walking away? Smart.[/white]")
            break

if __name__ == "__main__":
    play_game()