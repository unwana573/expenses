import random


def game():
    min = int(input("Give you minimumn number: ")) 
    max = int(input("Give you maximun number: ")) 
    range(min, max)
    secret_number = random.choice(range(min, max))
    # secret_number = random.choice(1, 100)

    attempts = 0  
    while True:
        game_data = int(input("Check: "))
        attempts += 1  

        
        if game_data < secret_number:
            print("Too low! Try again.")
        elif game_data > secret_number:
            print("Too high! Try again.")
        else:
            print("Correct! You found the number.")
            print("It took you", attempts, "attempts.")
            break 
game()