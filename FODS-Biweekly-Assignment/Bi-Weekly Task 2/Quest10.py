def number_guessing_game():
    secret_number = random.randint(1, 10)
    attempts = 3
 
    print("\nI'm thinking of a number between 1 and 10.")
    print(f"You have {attempts} attempts to guess it.")
 
    for attempt in range(1, attempts + 1):
        guess = int(input(f"\nAttempt {attempt}: Enter your guess: "))
 
        if guess == secret_number:
            print("Congratulations! You won!")
            return
        elif guess > secret_number:
            print("Too High.")
        else:
            print("Too Low.")
 
    print(f"\nSorry, you've used all your attempts. "
          f"The number was {secret_number}.")