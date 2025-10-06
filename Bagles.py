import random           # This is for importing random module
num_digits = 3          # The number of digits that the computer want choose and want us to guess
max_guesses = 10        # The number of max_guesses

def main():
    while True:
        sercretNum = getSecretNum()         # This a function that we will define later for getting the secret number
        print('I have thought up a number.\nYou have {} guesses to go.'.format(max_guesses))

        numGuesses = 1                      # This is the num of our guesses
        while numGuesses <= max_guesses:    # If num of my guesses is less than the max_guesses
            guess = ''                      # This is where we keep our guesses
            while len(guess) != num_digits or not guess.isdecimal():        # If guess is not 3 or it is not a digit
                print('Guess #{}:'.format(numGuesses))                      # Print {guess num} like, #1 guess
                guess = input('> ')                                         # user's input

            clues = getClues(guess, sercretNum)                             # This is a function that will be defined later with its two parameters (guess, secretNum)
            print(clues)                                                    # This prints the clues that we will define it later
            numGuesses += 1                                                 # Each time add 1 to number of guesses

            if guess == sercretNum:                                         # If the user guessed the secretNUm:
                break                                                       # Come out of loop
            if numGuesses > max_guesses:                                    # If user's number of guess is more than max_guesses
                print('You ran out of guesses.')                                     
                print('The answer was {}.'.format(sercretNum))
                print('Do you want to play again? (yes or no) ')
                if not input('> ').lower().startswith('y'):
                    break
        print('Thanks for playing! ')

    
def getSecretNum():                                                         # The function which is for geSecretNum()
    numbers = list('0123456789')                                            # list that computer will choose number from 
    random.shuffle(numbers)                                                 # Shuffle is for saying the computer to choose numbers in different orders

    secretNum = ''                                                          # This keeps secretNum
    for i in range(num_digits):                                             # For each num in num_digits which is 3
        secretNum += str(numbers[i])                                        # Add str[i] to secretNum
    return secretNum

def getClues(guess, secretNum):                                             # This is for getting clues which the user guess a number
    if guess == secretNum:                                                  # If user's guess == secretNum
        return 'You got it!'
    
    clues = []                                                              # This is for keeping our clues

    for i in range(len(guess)):                                             # For num in the lenght of guess
        if guess[i] == secretNum[i]:                                        # If a num of guess is exactly in secretNum position 
            clues.append('Fermi')
        elif guess[i] in secretNum:                                         # IF a num is in secretNum but different position
            clues.append('Pico')
    if len(clues) == 0:                                                     # If none of above clues are correct
        return 'Bagles'
    else:
        clues.sort()                                                        # Sort clues with alphabetical order
        return ' '.join(clues)                                              # Join the clues with a space ' '
    

if __name__ == '__main__':                                                  # Run the code
    main()
