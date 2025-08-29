"""EX02 - Chardle - A cute step toward Wordle."""

__author__ = "730772231"


def input_word() -> str:
    """Function that prompts a input and makes sure word is 5 characters"""
    word = input("Enter a 5-character word: ")
    # Asks the user to type in a word
    if len(word) < 5 or len(word) > 5:
        # Need the "or" to signify that word cannot be less than or greater than 5 characters
        print("Error: Word must contain 5 characters.")
        # Outcome when the if statement is satisfied (Happens when user inputs a word that is not euqal to 5 characters in length)
        exit()
        # Specifically exits the function
    return word


def input_letter() -> str:
    """Function that prompts for a character and makes sure its single"""
    letter = input("Enter a single character: ")
    # Asks the user to type in a character
    if len(letter) < 1 or len(letter) > 1:
        # Need the "or" to signify that character cannot be less than or greater than 1 character in length
        print("Error: Character must be a single character.")
        # Outcome when the if statement is satisfied (Happens when user inputs a character that is not euqal to 1 character in length)
        exit()
        # Specifically exits the function
    return letter


def contains_char(word: str, letter: str) -> None:
    """Function that counts instances of a specific character in a specific word in a specific index of said word"""
    print("Searching for " + letter + " in " + word)
    count = 0
    # Initializes the count to 0
    if word[0] == letter:
        print(letter + " found at index 0")
        # Searches for what index a character can be located inside a word
        count = count + 1
        # Increment count if the letter is found at index 0
    if word[1] == letter:
        print(letter + " found at index 1")
        count = count + 1
        # Increment count if the letter is found at index 1
    if word[2] == letter:
        print(letter + " found at index 2")
        count = count + 1
        # Increment count if the letter is found at index 2
    if word[3] == letter:
        print(letter + " found at index 3")
        count = count + 1
        # Increment count if the letter is found at index 3
    if word[4] == letter:
        print(letter + " found at index 4")
        count = count + 1
        # Increment count if the letter is found at index 4

    # Print the final results based on how many times the letter was found in the word
    if count == 0:
        print("No instances of " + letter + " found in " + word)
    elif count == 1:
        print("1 instance of " + letter + " found in " + word)
    else:
        print(str(count) + " instances of " + letter + " found in " + word)


# Main function that enables entire program to be executed
def main() -> None:
    word = input_word()
    letter = input_letter()
    contains_char(word, letter)


if __name__ == "__main__":
    main()
