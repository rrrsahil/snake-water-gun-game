# 🐍💧🔫 Snake, Water, Gun — Terminal Game

A fast-paced, interactive command-line implementation of the classic **Snake, Water, Gun** game built in Python. Challenge the computer, track your live score, and build your winning streak right from your terminal!

---

## ✨ Features

* **Zero External Dependencies:** Runs using Python's built-in `random` module—no extra installations required.
* **Live Scoreboard:** Tracks your wins, computer wins, draws, and active **winning streak** after every round.
* **Input Validation & Normalization:** Handles uppercase/lowercase letters, extra spaces, and invalid inputs gracefully without crashing.
* **Continuous Play Loop:** Play as many rounds as you want and view a clean **Final Score Summary** when you exit.

---

## 📜 Game Rules & Controls

Just like Rock, Paper, Scissors, each choice defeats one option and loses to another:

| Choice | Key | Internal Code | Defeats | Loses To |
| :--- | :---: | :---: | :--- | :--- |
| **Snake** 🐍 | `s` | `1` | **Water** (drinks water) | **Gun** (shot by gun) |
| **Water** 💧 | `w` | `-1` | **Gun** (drowns gun) | **Snake** (drunk by snake) |
| **Gun** 🔫 | `g` | `0` | **Snake** (shoots snake) | **Water** (drowned by water) |
| **Quit** 🚪 | `q` | — | Exits the game immediately | — |

---

## 🚀 Getting Started

### Prerequisites
* **Python 3.x** installed on your system.

### Running the Game
1. Save the Python code as `snake_water_gun.py`.
2. Open your terminal or command prompt and navigate to the project folder.
3. Run the script:
   ```bash
   python snake_water_gun.py
   ```

---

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

---

## 🛠️ Project Structure

```text
├── snake_water_gun.py   # Main game loop, win/loss logic, and scoreboard
└── README.md            # Project documentation
```

---

## 💡 Future Enhancements

* Add a **Best-of-N** tournament mode (e.g., Best of 5).
* Save an **all-time high streak** to a local text or JSON file.
* Add colored terminal output for wins, losses, and draws.

## 📄 License
This project is licensed under the **MIT License** — feel free to use and modify it.

## 👤 Author
Created by **[Alok Pandit]** — [GitHub Profile](https://github.com/rrrsahil)
