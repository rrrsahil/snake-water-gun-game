"""
Snake, Water, Gun Game
----------------------
A simple terminal game against the computer that tracks scores and win streaks.

Choice Mapping:
     1 : Snake  (beats Water)
    -1 : Water  (beats Gun)
     0 : Gun    (beats Snake)
"""

import random

choice_to_number = {"s": 1, "w": -1, "g": 0}
number_to_choice = {1: "snake", -1: "water", 0: "gun"}

# Score variables
player_score = 0
computer_score = 0
draw_count = 0
win_streak = 0

while True:

    computer_choice = random.choice([-1, 0, 1])

    player_input = (
        input("Enter your choice (s for snake, w for water, g for gun, q to quit): ")
        .lower()
        .strip()
    )

    # Exit game
    if player_input == "q":
        print("Thanks for playing!")
        break

    # Check input
    if player_input not in choice_to_number:
        print("Invalid choice! Please try again.")
        continue

    player_choice = choice_to_number[player_input]

    print(f"You chose: {number_to_choice[player_choice]}")
    print(f"Computer chose: {number_to_choice[computer_choice]}")

    if computer_choice == player_choice:
        print("Draw!")
        draw_count += 1
        win_streak = 0

    else:

        """
        Shorter way to check who wins:

        if (computer_choice - player_choice) == 1 or (computer_choice - player_choice) == -2:
            print("you win")
        else:
            print("you lose")
        """

        if computer_choice == -1 and player_choice == 1:
            print("You win!")
            player_score += 1
            win_streak += 1

        elif computer_choice == -1 and player_choice == 0:
            print("You lose!")
            computer_score += 1
            win_streak = 0

        elif computer_choice == 1 and player_choice == -1:
            print("You lose!")
            computer_score += 1
            win_streak = 0

        elif computer_choice == 1 and player_choice == 0:
            print("You win!")
            player_score += 1
            win_streak += 1

        elif computer_choice == 0 and player_choice == -1:
            print("You win!")
            player_score += 1
            win_streak += 1

        elif computer_choice == 0 and player_choice == 1:
            print("You lose!")
            computer_score += 1
            win_streak = 0

        else:
            print("Something went wrong!")

    # Display scoreboard
    print("\n---------- SCOREBOARD ----------")
    print(f"You: {player_score}")
    print(f"Computer: {computer_score}")
    print(f"Draws: {draw_count}")
    print(f"Winning Streak: {win_streak}")
    print("--------------------------------")

    # Play again
    play_again = input("\nDo you want to play again? (y/n): ").lower().strip()

    if play_again != "y":
        print("\n========== FINAL SCORE ==========")
        print(f"Your Score: {player_score}")
        print(f"Computer Score: {computer_score}")
        print(f"Total Draws: {draw_count}")
        print("Thanks for playing!")
        break