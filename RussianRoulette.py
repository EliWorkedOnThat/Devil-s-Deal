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
print("[bold magenta]Today's game will be Russian Roulette![/bold magenta]")
print("[bold red]I Only Play for Stakes tho...[/bold red]")
print("[bold red]Every time you win, I take a bullet. When my HP hits 0... I'm done.[/bold red]")
print("[bold red]But if I win? You lose something too. Pick files. They get deleted. No mercy.[/bold red]")

# Constants
DEALER_MAX_HP = 100
CHAMBER_SIZE = 6

# Draw dealer health bar
def draw_health_bar(hp, max_hp=DEALER_MAX_HP):
    filled = int((hp / max_hp) * 20)
    empty = 20 - filled
    bar = "█" * filled + "░" * empty
    color = "green" if hp > 50 else "yellow" if hp > 20 else "red"
    console.print(f"[cyan]Dealer HP: [{color}]{bar}[/{color}] {hp}/{max_hp}[/cyan]")

# Suspense effect
def suspense():
    for _ in range(3):
        print("[white]...[/white]")
        time.sleep(0.4)

# Get bullet count
def get_bullet_count():
    print("\n[bold red]How many bullets do you want to load?[/bold red]")
    print("[yellow]1 → low risk / low reward[/yellow]")
    print("[yellow]5 → high risk / high reward[/yellow]")

    while True:
        try:
            bullets = int(input("Bullets (1-5): "))
            if 1 <= bullets <= 5:
                return bullets
            print("[white]Enter a number between 1 and 5.[/white]")
        except ValueError:
            print("[white]Numbers only.[/white]")

# Get stakes
def get_stakes(num_files):
    stakes = []
    print(f"\n[bold red]You must stake {num_files} file(s)/folder(s).[/bold red]")

    for i in range(num_files):
        while True:
            path = input(f"Stake {i + 1}/{num_files} → Enter path: ").strip()
            p = Path(path)

            if p == Path("/") or str(p).upper() == "C:\\":
                print("[bold red]Not your entire system. Try again.[/bold red]")
                continue

            if p.exists():
                if p in stakes:
                    print("[bold red]Already chosen. Pick something else.[/bold red]")
                    continue

                kind = "folder" if p.is_dir() else "file"
                console.print(f"[bold red]Staking {kind}: {p}[/bold red]")

                confirm = input("Confirm? (yes/no): ").lower()
                if confirm == "yes":
                    stakes.append(p)
                    break
            else:
                print("[white]Path doesn't exist.[/white]")

    return stakes

# Delete stakes — with Second Chance logic
def delete_stakes(stakes):
    if has_item("Second Chance"):
        print(f"[bold yellow]You have a Second Chance item! Use it to save ALL staked files?[/bold yellow]")
        choice = input("Use Second Chance? (yes/no): ").lower()
        if choice == "yes":
            consume_item("Second Chance")
            print("[bold green]Second Chance used! Your files are safe... this time.[/bold green]")
            return

    for path in stakes:
        try:
            if path.is_file():
                path.unlink()
            elif path.is_dir():
                shutil.rmtree(path)
            print(f"[bold red]{path} — deleted.[/bold red]")
        except Exception as e:
            print(f"[bold red]Error deleting {path}: {e}[/bold red]")

# Spin chamber
def spin_chamber(bullets):
    chamber = ["💀"] * bullets + ["○"] * (CHAMBER_SIZE - bullets)
    random.shuffle(chamber)
    return chamber

# Pull trigger
def pull_trigger(chamber):
    return chamber.pop() == "💀"

# Play one round
def play_round(dealer_hp):
    bullets = get_bullet_count()
    damage = bullets * 10
    stakes = get_stakes(bullets)

    chamber = spin_chamber(bullets)

    print(f"\n[cyan]Chamber loaded with {bullets} bullet(s)...[/cyan]")

    current_turn = random.choice(["player", "dealer"])
    print(f"[bold yellow]{current_turn.capitalize()} starts![/bold yellow]\n")

    while True:
        input(f"[white]{current_turn.capitalize()} pulls the trigger... (Enter)[/white]")
        suspense()

        fired = pull_trigger(chamber)

        if fired:
            if current_turn == "dealer":
                print(f"\n[bold green]🔫 BANG! Dealer got hit! -{damage} HP[/bold green]")
                dealer_hp -= damage
                draw_health_bar(max(dealer_hp, 0))

                # Award coins on player win
                coins_earned = bullets * 10
                add_coins(coins_earned)
                print(f"[bold yellow]+{coins_earned} coins earned! Total: {get_coins()} coins[/bold yellow]")

                if dealer_hp <= 0:
                    print("\n[bold magenta]The dealer collapses. You win.[/bold magenta]")
                    return dealer_hp, True

            else:
                print(f"\n[bold red]🔫 BANG! You lost... your stakes are gone.[/bold red]")
                delete_stakes(stakes)

            return dealer_hp, False

        else:
            print("[white]Click...[/white]\n")

        current_turn = "dealer" if current_turn == "player" else "player"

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

            dealer_hp, game_over = play_round(dealer_hp)

            if game_over:
                break

            input("\n[white]Press Enter to continue...[/white]")

        except KeyboardInterrupt:
            print("\n[white]Walking away? Smart.[/white]")
            break

if __name__ == "__main__":
    play_game()