import random

print("Let's play a number guessing game!")
print("I'm thinking of a mnumber between 1 and 100.")

number = random.randint(1, 100) 
attempt = 0

guess = int(input("Enter your guess(number between 1 and 100):"))
attempt += 1

while True:
    if guess < number :
        print("Too Low! Try higher.")

    elif guess > number :
        print("Too High! Try lower.")

    else :
        print(f"Congratulations! You have guessed the number in {attempt} attempts.")
        break

    