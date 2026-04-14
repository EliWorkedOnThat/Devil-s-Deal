import random
import time
import os
import shutil
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import print
from Shop import add_coins, get_coins, has_item, consume_item

console = Console()

TRACK_LENGTH = 30
DEALER_MAX_HP = 100

# Welcome Message
print("[bold magenta]Welcome to Devil's Deal![/bold magenta]")
print("[bold magenta]Today's game will be Horse Racing![/bold magenta]")
print("[bold red]I Only Play for Stakes tho...[/bold red]")
print("[bold red]Every time you win, I take a bullet. When my HP hits 0... I'm done.[/bold red]")
print("[bold red]But if I win? You lose something too. Pick files. They get deleted. No mercy.[/bold red]")

HORSES = [
    {"name": "Hellfire",   "emoji": "🔴🐴", "color": "bold red"},
    {"name": "Pale Rider", "emoji": "⚪🐴", "color": "bold white"},
    {"name": "Shadowmere", "emoji": "🟣🐴", "color": "bold magenta"},
    {"name": "Goldrush",   "emoji": "🟡🐴", "color": "bold yellow"},
]

# STAKE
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
            print("[white]Invalid path. Don't be a coward... add a real file![/white]")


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

# DISPLAY
def draw_health_bar(hp, max_hp=DEALER_MAX_HP):
    filled = int((hp / max_hp) * 20)
    empty = 20 - filled
    bar = "█" * filled + "░" * empty
    color = "green" if hp > 50 else "yellow" if hp > 20 else "red"
    console.print(f"[cyan]Dealer HP: [{color}]{bar}[/{color}] {hp}/{max_hp}[/cyan]")


def render_track(positions, winner_idx=None):
    os.system("cls" if os.name == "nt" else "clear")
    console.print(Panel(
        "[bold magenta]🏇  DEVIL'S RACE TRACK  🏇[/bold magenta]",
        border_style="red"
    ))

    for i, horse in enumerate(HORSES):
        pos = positions[i]
        track = [" "] * TRACK_LENGTH

        place = min(pos, TRACK_LENGTH - 1)
        track[place] = horse["emoji"]

        track_str = "".join(track)
        finish = "[bold white]‖[/bold white]"

        label = f"[{horse['color']}]{horse['name']:12}[/{horse['color']}]"

        if winner_idx is not None and winner_idx == i:
            label = f"[bold yellow]👑 {horse['name']:10}[/bold yellow]"

        console.print(f"{label} |{track_str}{finish}")

    print()

# COMMENTARY
def get_commentary(positions, player_choice, last_comment):
    player_name = HORSES[player_choice]["name"]
    leading_idx = max(range(4), key=lambda i: positions[i])
    leading_name = HORSES[leading_idx]["name"]
    max_pos = max(positions)
    progress = max_pos / TRACK_LENGTH  # 0.0 → 1.0
    gap = positions[leading_idx] - positions[player_choice]

    comments_early = [
        "[dim]And they're off![/dim]",
        f"[dim]{player_name} bursts out of the gate...[/dim]",
        "[dim]The Devil watches with a grin...[/dim]",
        "[dim]Four horses. One file. No mercy.[/dim]",
    ]
    comments_mid_leading = [
        f"[bold green]{player_name} is pulling ahead![/bold green]",
        f"[bold green]{player_name} looks strong![/bold green]",
        "[bold green]Your horse is in the lead — don't celebrate yet.[/bold green]",
        f"[bold green]{player_name} setting the pace![/bold green]",
    ]
    comments_mid_losing = [
        f"[bold red]{player_name} is falling behind...[/bold red]",
        f"[bold red]{leading_name} is pulling away. Your file is sweating.[/bold red]",
        f"[bold red]The Devil licks his lips. {player_name} is struggling.[/bold red]",
        f"[bold red]{player_name} needs a miracle right now.[/bold red]",
    ]
    comments_mid_close = [
        "[bold yellow]It's neck and neck![/bold yellow]",
        "[bold yellow]Too close to call...[/bold yellow]",
        f"[bold yellow]{player_name} and {leading_name} trading blows![/bold yellow]",
        "[bold yellow]Anyone's race right now![/bold yellow]",
    ]
    comments_final_leading = [
        f"[bold green]{player_name} is almost there — COME ON![/bold green]",
        "[bold green]Don't choke. Don't choke. DON'T CHOKE.[/bold green]",
        f"[bold green]{player_name} inches toward glory![/bold green]",
    ]
    comments_final_losing = [
        f"[bold red]{player_name} is fading... your file is doomed.[/bold red]",
        "[bold red]The Devil is already reaching for the delete key.[/bold red]",
        f"[bold red]{player_name} can't hold on... it's over.[/bold red]",
    ]

    if progress < 0.25:
        pool = comments_early
    elif progress < 0.75:
        if gap <= 2:
            pool = comments_mid_close
        elif leading_idx == player_choice:
            pool = comments_mid_leading
        else:
            pool = comments_mid_losing
    else:
        if leading_idx == player_choice:
            pool = comments_final_leading
        else:
            pool = comments_final_losing

    # Avoid repeating the same line twice in a row
    available = [c for c in pool if c != last_comment]
    if not available:
        available = pool

    return random.choice(available)

# RACE ENGINE
def run_race(player_choice: int) -> int:
    positions = [0] * 4
    speed_weights = [random.uniform(0.7, 1.3) for _ in range(4)]
    last_comment = ""
    tick = 0

    render_track(positions)

    while True:
        for i in range(4):
            step = random.randint(0, 3)
            step = round(step * speed_weights[i])
            positions[i] = min(positions[i] + step, TRACK_LENGTH)

        # Refresh commentary every 3 ticks
        if tick % 3 == 0:
            last_comment = get_commentary(positions, player_choice, last_comment)

        render_track(positions)
        console.print(last_comment)
        time.sleep(0.18)
        tick += 1

        winners = [i for i, p in enumerate(positions) if p >= TRACK_LENGTH]
        if winners:
            winner = winners[0]
            render_track(positions, winner_idx=winner)
            return winner

# PICK HORSE
def pick_horse() -> int:
    console.print("\n[bold magenta]--- Choose Your Horse ---[/bold magenta]")
    for i, horse in enumerate(HORSES):
        console.print(f"  [bold]{i+1}.[/bold] {horse['emoji']}  [{horse['color']}]{horse['name']}[/{horse['color']}]")

    while True:
        choice = input("\nPick a horse (1-4): ").strip()
        if choice in ["1", "2", "3", "4"]:
            return int(choice) - 1
        print("[white]Enter 1, 2, 3, or 4.[/white]")

# MAIN ENTRY
def play_horse_race(dealer_hp: int = 100) -> int:
    while True:
        try:
            console.print(Panel(
                "[bold red]🎲 DEVIL'S HORSE RACE 🎲\nPick your horse. Stake a file. The Devil decides.[/bold red]",
                border_style="magenta"
            ))

            draw_health_bar(dealer_hp)
            console.print(f"[yellow]Coins: {get_coins()}[/yellow]\n")

            stake = get_stake()
            player_choice = pick_horse()

            chosen = HORSES[player_choice]
            console.print(f"\n[bold]You backed: [{chosen['color']}]{chosen['name']}[/{chosen['color']}] {chosen['emoji']}[/bold]")
            console.print(f"[bold red]Stake: {stake}[/bold red]")
            input("\nPress Enter to start the race...")

            winner_idx = run_race(player_choice)
            winning_horse = HORSES[winner_idx]

            console.print(f"\n[bold yellow]🏆 {winning_horse['emoji']}  {winning_horse['name']} wins the race![/bold yellow]")
            time.sleep(1)

            if winner_idx == player_choice:
                dealer_hp -= 10
                add_coins(10)
                console.print(f"[bold green]Your horse won! The dealer takes a bullet. (-10 HP)[/bold green]")
                console.print(f"[bold yellow]+10 coins! Total: {get_coins()} coins[/bold yellow]")
                draw_health_bar(dealer_hp)

                if dealer_hp <= 0:
                    console.print("\n[bold magenta]The dealer collapses. He's dead. You win... this time.[/bold magenta]")
                    break
            else:
                console.print(f"[bold red]Your horse lost. The Devil grins. '{stake}' is gone.[/bold red]")
                delete_stake(stake)

            console.print("\n[white]Press Enter to continue...[/white]")
            input()

        except KeyboardInterrupt:
            print("\n[white]Running away? Smart.[/white]")
            break

    return dealer_hp


if __name__ == "__main__":
    play_horse_race()