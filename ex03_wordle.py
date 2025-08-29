"""EX03 - Wordle - A fun remake of the popular word game - Wordle!"""

__author__ = "730772231"


def input_guess(secret_word_len: int) -> str:
    """Prompts user to input a word of required length"""
    guess = input(f"Enter a {secret_word_len} character word: ")
    # Continues prompting them until they provide a guess of the correct length
    while len(guess) != secret_word_len:
        # When guess does not equal 5, user will be asked again
        guess = input(f"That wasn't {secret_word_len} chars! Try again: ")
    # Returns satisfactory guess when word of correct length is given
    return guess


def contains_char(secret_word: str, char_guess: str) -> bool:
    """Function that counts instances of a specific character in the secret word"""
    assert len(char_guess) == 1
    # Asserts char_guess is a single character (error raised if not true)
    i = 0
    # Initializes index to 0
    while i < len(secret_word):
        # While loop that runs as long as i is less than the length of secret word
        if secret_word[i] == char_guess:
            return True
        # Return true if character mathces char_guess
        i += 1
        # Goes up an index to search next character
    return False
    # Returns false if while loop sees no instances of tge character


def emojified(guess: str, secret: str) -> str:
    """Uses emojis to visually represent accuracy of guess in relation to secret word"""
    assert len(guess) == len(secret)
    # Asserts that the lengths of guess and secret are equal so allows for comparison

    WHITE_BOX: str = "\U00002B1C"
    # Characters that aren't in secret word
    GREEN_BOX: str = "\U0001F7E9"
    # Characters that are om secret word and are located in exact index as guess
    YELLOW_BOX: str = "\U0001F7E8"
    # Characters that are in secret word but out of position

    result: str = ""
    # Initializes local variable result with an empty string to carry result of emojis
    i = 0
    # Initializes index to 0 to go through guesses
    while i < len(guess):
        # Need while loop to go through each character in guess
        if guess[i] == secret[i]:
            # Checks if character is correct and in the correct index
            result += GREEN_BOX
            # Adds green box to indicate correct position
        elif contains_char(secret, guess[i]):
            # Checks if character is even in secret word given index of character is off
            result += YELLOW_BOX
            # Adds yellow box to indicate a character present but in wrong position
        else:
            result += WHITE_BOX
            # If other conditions fail, adds white to indicate character not present
        i += 1
        # Add one more to index to move along characters

    return result
    # Returns the string of emojis in the variable that was initialized earlier


def main(secret: str) -> None:
    """Bring together functions that handles the logic of the Wordle game loop"""
    turns = 1
    # Initializes a counter for the number of attempts the player has made, starts at 1
    max_turns = 6
    # Sets the max number of tries (In Wordle its 6)
    word_length = len(secret)
    #
    while turns <= max_turns:
        # Runs as long as number of turns is less than or equal to 6
        print(f"=== Turn {turns}/{max_turns} ===")
        # Prints the current turn number out of 6
        guess = input_guess(word_length)
        # Makes sure user guess is correct length
        result = emojified(guess, secret)
        # Goes to the emoji function and utillizes its results
        print(result)
        # Shows user the results of said emojis

        if guess == secret:
            # Conditional if user guesses word correctly
            print(f"You won in {turns}/{max_turns} turns!")
            # Tells user they won
            return
            # Exits function and game is over cuz user won

        turns += 1
        # Adds one turn after every guess during while loop

    print(f"X/{max_turns} - Sorry, try again tomorrow!")
    # This is printed if user tries 6 times and still hasn't guessed the word


if __name__ == "__main__":
    """Makes it possible to run Python program as a module"""
    main(secret="")
    # Codes is the secret 5 letter word for Wordle right now
