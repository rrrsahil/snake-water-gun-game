# 🐍💧🔫 Snake, Water, Gun Game

A simple and interactive command-line Snake, Water, Gun game built using Python. Play against the computer, track your scores, and maintain your winning streak!

---

## 📋 Table of Contents

- Overview
- Features
- Game Rules
- Tech Stack
- Installation & Setup
- How to Play
- Sample Gameplay
- Project Structure
- Future Improvements
- License
- Author

---

## 📖 Overview

Snake, Water, Gun is a classic terminal-based game in which the player competes against the computer.

The computer randomly selects Snake, Water, or Gun. The game compares both choices, determines the winner, and updates the scoreboard after every round.

Players can continue playing multiple rounds or exit the game whenever they want.

## ✨ Features

- **Player vs. Computer:** Play against the computer using random choices.
- **Score Tracking:** Tracks player wins, computer wins, and draws.
- **Winning Streak:** Tracks consecutive rounds won by the player.
- **Input Validation:** Handles invalid inputs without terminating the game.
- **Input Normalization:** Accepts uppercase and lowercase inputs and removes extra spaces.
- **Replay Option:** Continue playing or finish the game after each round.
- **Final Score:** Displays the final scoreboard when the player finishes the game.
- **Zero External Dependencies:** Uses Python's built-in `random` module.

## 🎯 Game Rules

The game has three choices: Snake, Water, and Gun.

| Player Choice | Beats | Loses To |
|---|---|---|
| Snake 🐍 | Water 💧 | Gun 🔫 |
| Water 💧 | Gun 🔫 | Snake 🐍 |
| Gun 🔫 | Snake 🐍 | Water 💧 |

**Input Options:**

| Key | Choice |
|---|---|
| `s` | Snake |
| `w` | Water |
| `g` | Gun |
| `q` | Quit Game |

**Game Conditions:**
- Snake drinks Water.
- Water drowns Gun.
- Gun shoots Snake.
- If both players choose the same option, the round is a draw.

## 🛠️ Tech Stack

- **Programming Language:** Python 3
- **Module:** Random (Built-in Python Module)
- **Tools:** VS Code, Git, GitHub

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/rrrsahil/snake-water-gun-game.git
```

### 2. Navigate to the project directory

```bash
cd snake-water-gun-game
```

### 3. Run the Python file

```bash
python snake_water_gun.py
```

No external libraries are required.

## 🕹️ How to Play

1. Run the Python file in your terminal.
2. Enter your choice:
   - `s` for Snake
   - `w` for Water
   - `g` for Gun
3. The computer randomly selects its choice.
4. The game displays both choices and the round result.
5. Check the updated scoreboard and winning streak.
6. Enter `y` to continue playing or `n` to finish the game.
7. Enter `q` when prompted for your choice to quit immediately.

## 🖥️ Sample Gameplay

```text
Enter your choice (s for snake, w for water, g for gun, q to quit): s

You chose: snake
Computer chose: water
You win!

---------- SCOREBOARD ----------
You: 1
Computer: 0
Draws: 0
Winning Streak: 1
--------------------------------

Do you want to play again? (y/n): n

========== FINAL SCORE ==========
Your Score: 1
Computer Score: 0
Total Draws: 0
Thanks for playing!
```

*Note: Computer choices are random, so actual gameplay may vary.*

## 📁 Project Structure

```text
snake-water-gun-game/
│
├── .github/
├── LICENSE
├── README.md
└── snake_water_gun.py
```

## 🔮 Future Improvements

- Add Best of 3 and Best of 5 game modes.
- Save scores and game history.
- Add colored terminal output for wins, losses, and draws.
- Create a graphical user interface (GUI).

## 📄 License

This project is licensed under the **MIT License**. You are free to use, modify, and distribute the software under its license terms. See the [LICENSE](LICENSE) file for details.

## 👤 Author

**Alok Pandit**

- GitHub: [@rrrsahil](https://github.com/rrrsahil)
