import random
"""Rock Paper Scissors game with a small API for testing.

This file is the runnable CLI and exposes `determine_winner()` so tests
can validate game logic.
"""

choices = ["rock", "paper", "scissors"]


def determine_winner(user: str, computer: str) -> str:
    """Return the winner of a round.

    Returns:
        'tie' if it's a tie,
        'user' if the user wins,
        'computer' if the computer wins.
    """
    user = user.lower()
    computer = computer.lower()
    if user == computer:
        return "tie"
    if (user == "rock" and computer == "scissors") or \
       (user == "paper" and computer == "rock") or \
       (user == "scissors" and computer == "paper"):
        return "user"
    return "computer"


def main() -> None:
    print("🎮 Welcome to Rock Paper Scissors!")
    while True:
        user = input("\nEnter rock, paper, or scissors: ").lower()

        if user not in choices:
            print("❌ Invalid choice! Please try again.")
            continue

        computer = random.choice(choices)

        print("You chose:", user)
        print("Computer chose:", computer)

        result = determine_winner(user, computer)
        if result == "tie":
            print("🤝 It's a Tie!")
        elif result == "user":
            print("🎉 You Win!")
        else:
            print("😢 Computer Wins!")

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("👋 Thanks for playing!")
            break


if __name__ == "__main__":
    main()