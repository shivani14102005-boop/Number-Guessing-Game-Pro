import random
secret_number = random.randint(1, 10)
guess = int(input("Guess a number between 1 to 10: "))
if guess == secret_number:
    print("you Win!")
elif guess > secret_number:
    print("Too high!")
    print("sorry you Lost!")
elif guess < secret_number:
    print("Too Low!")
    print("sorry you Lost!")
print("The secret number was: ",secret_number)