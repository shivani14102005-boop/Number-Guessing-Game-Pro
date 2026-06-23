import random
secret_number = random.randint(1,10)
attempts = 3
while attempts > 0:
    guess = int(input("Guess a number between 1 to 10: "))
    if guess == secret_number:
        print("You win!")
        break
    elif abs(guess - secret_number) <= 2:
        print("Very close!")
    elif guess > secret_number:
        print("Too High!")
    else:
        print("Too Low!")

    attempts = attempts -1
    print("Attempts left: ",attempts)
if attempts == 0:
    print("You lose!")
    print("The secret number was: ",secret_number)