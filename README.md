# 😈 Devil's Deal

A terminal Blackjack game where the dealer has a health bar and your files are on the line.

---

## What is this?

Devil's Deal is a blackjack game with actual consequences. Every round you play, you stake a real file or folder on your machine. Win, and the dealer takes a bullet — losing 10HP from his health bar. Lose, and that file is **gone. Permanently. No recycle bin. No recovery.**

The goal is to drain the dealer's 100HP before he wipes everything you own.

---

## ⚠️ WARNING

**This program permanently deletes files from your system. It does NOT send them to the recycle bin. There is no undo.**

- Do not stake anything you actually care about unless you mean it
- Do not stake system folders, documents, or anything irreplaceable
- You have been warned. Twice. Don't come crying.

---

## Features

-  Full Blackjack logic with proper Ace handling (1 or 11)
-  Dealer health bar that depletes as you win
-  Real file/folder deletion on dealer wins (recursive — wipes everything inside folders too)
-  Color-coded terminal output via `rich`
-  Continuous play until the dealer dies or you rage quit
-  Blocks staking root directories (`/`, `C:\`) so you can't nuke your entire system by accident
-Russian Roulette mode with turn-based gameplay (random starting player, -alternating turns, and a single shuffled chamber where probability -increases each round)
---

## Installation

```bash
git clone https://github.com/yourusername/devils-deal
cd devils-deal
pip install rich
python devils_deal.py
```

---

## How to Play

1. Run the game
2. Each round, enter the path of a file or folder you want to stake
3. Confirm your stake
4. Play Blackjack — hit or stand
5. **You win** → dealer loses 10HP
6. **Dealer wins** → your staked file is deleted
7. **Tie** → stake is safe, round resets
8. Drain the dealer to 0HP to win the game

---

## Rules

- Standard Blackjack rules apply
- Dealer must hit below 17, stands at 17 or above
- Aces count as 11, reduced to 1 if you'd bust
- Face cards (Jack, Queen, King) = 10

---

## Requirements

- Python 3.7+
- `rich` library

```bash
pip install rich
```

---

## Disclaimer

This project is a joke/experiment. The author takes no responsibility for any files you lose playing this game. You confirmed the deletion. Twice. That's on you.

---

## Contributing

Found a bug? Want to add multiplayer? Double down mechanic? Split hands? Open a PR.

---

*Built for fun. Inspired by the idea that stakes make everything more interesting.*