😈 Devil's Deal

A terminal-based high-stakes game collection where losing doesn’t just cost points — it costs your actual files.

What is this?

Devil's Deal is a collection of risk-heavy terminal games where every round you play, you stake a real file or folder from your system.

Win → you damage the dealer
Lose → your file is permanently deleted

No recycle bin. No recovery. No mercy.

Your objective: drain the dealer’s 100HP before your system gets wiped piece by piece.

🎮 Game Modes
🃏 Blackjack (Classic Mode)
Standard Blackjack rules
Beat the dealer to deal 10HP damage
Lose → your staked file is deleted
🔫 Russian Roulette Mode
Turn-based gameplay between you and the dealer
Random starting player
One shuffled chamber
Probability of losing increases every round
Lose your turn → your file is gone
(Coming Soon)
💣 Mines Mode (in development)
⚠️ WARNING

This program permanently deletes files from your system.

There is:

❌ No recycle bin
❌ No undo
❌ No recovery
Seriously:
Do NOT stake anything important
Do NOT stake system folders
Do NOT test this with real data you care about

You’ve been warned. Twice.

✨ Features
Multiple game modes (Blackjack + Russian Roulette)
Real file/folder deletion (recursive for folders)
Dealer health system (100HP)
Color-coded terminal UI using rich
Continuous gameplay loop
Root directory protection (/, C:\) to prevent total system destruction
Increasing risk mechanics (Russian Roulette probability scaling)
📦 Installation
git clone https://github.com/EliWorkedOnThat/Devil-s-Deal.git
cd Devil-s-Deal
pip install rich
python devils_deal.py
🕹️ How to Play
Launch the game
Choose your game mode
Enter a file or folder path to stake
Confirm your decision
Play the game
Outcomes:
You win → Dealer loses HP
You lose → Your file is deleted
Tie (Blackjack only) → Nothing happens
📜 Rules (Blackjack)
Dealer hits below 17, stands at 17+
Aces = 1 or 11 (auto-adjusted)
Face cards = 10
Standard Blackjack gameplay
🧠 Requirements
Python 3.7+
rich
pip install rich
⚖️ Disclaimer

This project is an experiment.

If you lose files:

That was your decision
You confirmed it
The code did exactly what it said
🤝 Contributing

Ideas you could add:

Split hands (Blackjack)
Double down
Multiplayer mode
Leaderboard system
Additional game modes

Pull requests are welcome.

🧩 Final Note

Games are more interesting when there’s something real on the line.

If you want, next step I’d strongly recommend:

Add screenshots or GIFs (this massively boosts how your repo looks)
Add a demo mode (fake files) so people can try it safely

I can help you set that up too.