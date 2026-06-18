import random


def choose_difficulty():
    options = {
        "1": ("Easy", 1, 20, 10),
        "2": ("Medium", 1, 100, 7),
        "3": ("Hard", 1, 1000, 10),
    }
    print("Choose difficulty:\n 1) Easy (1-20, 10 attempts)\n 2) Medium (1-100, 7 attempts)\n 3) Hard (1-1000, 10 attempts)")
    while True:
        choice = input("Select 1-3 (default 2): ").strip()
        if choice == "":
            choice = "2"
        if choice in options:
            name, low, high, attempts = options[choice]
            return name, low, high, attempts
        print("Invalid choice. Enter 1, 2, or 3.")


def play_once():
    name, low, high, max_attempts = choose_difficulty()
    secret = random.randint(low, high)
    print(f"\nI'm thinking of a number between {low} and {high} ({name}).")
    print(f"You have {max_attempts} attempts to guess it. Good luck!\n")

    attempts = 0
    while attempts < max_attempts:
        attempts += 1
        prompt = f"Attempt {attempts}/{max_attempts} - Enter your guess: "
        guess_str = input(prompt).strip()

        if guess_str.lower() in ("q", "quit", "exit"):
            print("Quitting this round.")
            return

        if not (guess_str.lstrip("-+").isdigit()):
            print("Please enter a valid integer.")
            attempts -= 1
            continue

        guess = int(guess_str)
        if guess == secret:
            print(f"Correct! You guessed the number in {attempts} attempts.\n")
            return
        if guess < secret:
            print("Too low.")
        else:
            print("Too high.")

        remaining = max_attempts - attempts
        if remaining:
            print(f"{remaining} attempts remaining.\n")

    print(f"Out of attempts. The number was {secret}. Better luck next time!\n")


def main():
    print("NUMBER GUESSING GAME")
    print("Type 'q' or 'quit' during a round to stop that round.")

    while True:
        play_once()
        again = input("Play again? (y/n, default y): ").strip().lower()
        if again == "" or again.startswith("y"):
            continue
        break


if __name__ == "__main__":
    main()
