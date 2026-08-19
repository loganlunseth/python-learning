#Title
print("================================")
print("      NUMBER GUESSING GAME")
print("================================")
print("I'm thinking of a number between 1 and 100.")
print("Can you guess what it is?")
play_again = "yes"
#Outer loop to allow the user to play again
while play_again == "yes":
    import random
    secret_number = random.randint(1, 100)
    guess = 0
    attempts = 0
    #Inner loop to allow the user to keep guessing until they get it right
    while guess != secret_number and attempts < 10:
        guess = int(input("What's your guess? "))
        attempts += 1
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print("You got it!")
    #After the inner loop ends, check if the user guessed the number or used all attempts
    if guess == secret_number:
        print("Congratulations! You guessed the number in " + str(attempts) + " attempts.")
    else:
        print("Sorry, you've used all your attempts. The number was " + str(secret_number) + ".")
    #Ask the user if they want to play again
    play_again = input("Do you want to play again? (yes/no) ").lower()
    #If the user doesn't want to play again, print a goodbye message
    if play_again == "no":
        print("Thanks for playing! Goodbye!")