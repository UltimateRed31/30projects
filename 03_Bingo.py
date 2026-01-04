# Imports and Global variables
import random

MAX_VALUE = 10
MIN_VALUE = 1
MAX_GUESS_COUNT = 3

# generate a random number
def generate_random():
    return random.randint(MIN_VALUE,MAX_VALUE)


# get user input as guess
def get_user_input():
    print(f"guess a number between {MIN_VALUE} and {MAX_VALUE}")
    while True:
        try:
            user_input = int(input("enter your guess: "))
        except ValueError:
            print("Error: Please eneter a valid number")
        else:
            return user_input


# check the guessed number
def check_guess(user_input, rand_number):
    return (user_input == rand_number)


# main function
def play():
    rand_number = generate_random()
    print(f"the random number is {rand_number}")

    count = 0
    while count < MAX_GUESS_COUNT:
        user_input = get_user_input()
        if (check_guess(user_input,rand_number)):
            print("you win!")
            return
        count = count + 1
        print(f"{MAX_GUESS_COUNT-count} more guesses left")
    else:
        print("you couldn't guess the number and ran out of your guesses!")
    return
        
# run play in a loop
def main():
    key_input = "y"
    while(key_input=="y"):
        play()
        key_input=input("do you want to play again (y/n)? ")
    else:
        return 0

# run main
if __name__ == "__main__" :
    main()


