
import random

while True:
    die = input(" enter the die: ")

    if die == "1":
        while True:
            user_input = input("roll a die (y/n): ").lower().strip()

            if user_input == 'y':
                dice1 = random.randint(1, 6)
                print(f"You rolled a ({dice1})!")

            elif user_input == 'n':
                print("Thanks for playing!")
                break

            else:
                print("Invalid input. Please enter 'y' or 'n'.")

    elif die == "2":
        while True:
            user_input = input("roll a die (y/n): ").lower().strip()

            if user_input == 'y':
                dice1 = random.randint(1, 6)
                dice2 = random.randint(1, 6)
                print(f"You rolled a ({dice1},{dice2})!")

            elif user_input == 'n':
                print("Thanks for playing!")
                break

            else:
                print("Invalid input. Please enter 'y' or 'n'.")

    elif die == "3":
        while True:
            user_input = input("roll a die (y/n): ").lower().strip()

            if user_input == 'y':
                dice1 = random.randint(1, 6)
                dice2 = random.randint(1, 6)
                dice3 = random.randint(1, 6)
                print(f"You rolled a ({dice1}, {dice2}, {dice3})!")

            elif user_input == 'n':
                print("Thanks for playing!")
                break

            else:
                print("Invalid input. Please enter 'y' or 'n'.")
    else:
        print("Invalid input. Please enter '1', '2', or '3' for \n the number of dice.")
