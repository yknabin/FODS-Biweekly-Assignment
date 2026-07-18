def dice_rolling_game():
    user_score = 0
    computer_score = 0
    rounds = 5
 
    print("Welcome to the Dice Rolling Game! Best of 5 rounds.\n")
 
    for round_num in range(1, rounds + 1):
        input(f"Press Enter to roll for Round {round_num}...")
        user_roll = random.randint(1, 6)
        computer_roll = random.randint(1, 6)
 
        print(f"You rolled: {user_roll}")
        print(f"Computer rolled: {computer_roll}")
 
        if user_roll > computer_roll:
            print("You win this round!\n")
            user_score += 1
        elif computer_roll > user_roll:
            print("Computer wins this round!\n")
            computer_score += 1
        else:
            print("This round is a draw!\n")
 
    print("----- Final Results -----")
    print(f"Your total wins    : {user_score}")
    print(f"Computer total wins: {computer_score}")
 
    if user_score > computer_score:
        print("Congratulations, YOU WIN the game!")
    elif computer_score > user_score:
        print("The COMPUTER WINS the game!")
    else:
        print("The game is a DRAW!")
 
