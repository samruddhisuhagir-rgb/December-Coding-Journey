guess = 0
tries = 0

while guess != 7:
    guess = int(input("Guess the secret number: "))
    if guess > 7:
        print("Too High")
    elif guess < 7:
        print("Too Low")
    else:
        print("Correct! You won!")
    tries += 1

    if tries == 5 and guess != 7:
        print("Game Over!")
        break  