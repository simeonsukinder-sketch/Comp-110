"""Exercise where we will continue building list utility functions!"""

__author__ = "730772231"


def invert(input_dict: dict[str, str]) -> dict[str, str]:
    """Function that inverts the keys and values of the input dictionary."""
    result: dict[str, str] = {}
    # Initializes empty dictionary for result
    for key in input_dict:
        value = input_dict[key]
        # Iterates over each key and finds value for given key
        if value in result:
            raise KeyError(
                "Dictionary keys are not unique. Duplicate key values found "
            )
            # Raises KeyError if duplicate value is found
        result[value] = key
        # Current key is now the value of the new dictionary to invert
    return result
    # Returns inverted dict


def favorite_color(favorites: dict[str, str]) -> str:
    """Function that returns most popular favorite color"""
    color_count: dict[str, int] = {}
    # Establish empty dictionary
    most_popular: str = ""
    highest_count = 0
    # Variables to track most popular color and the highest count of instances of a color

    for person in favorites:
        color = favorites[person]
        # Gets favorite color for person

        if color in color_count:
            color_count[color] += 1
            # increment count
        else:
            color_count[color] = 1
            # Initializes count for color already present

        if color_count[color] > highest_count:
            most_popular = color
            highest_count = color_count[color]
            # Updates highest count and most popular color

        elif color_count[color] == highest_count and most_popular == "":
            most_popular = color
            # Updates most popular only if it hasn't been set yet.

    return most_popular
    # Returns most popular color


def count(items: list[str]) -> dict[str, int]:
    """Produces dict where each key is a unique value in the given list and each value associated is the count of the number of times that value appeared in the input list"""
    result: dict[str, int] = {}
    # Initializes empty dict
    for item in items:
        # :oops through each item
        if item in result:
            result[item] += 1
            ## Check if the item is already a key in the result dictionary and increments
        else:
            result[item] = 1
    return result


# Return the resulting dictionary with counts


def alphabetizer(words: list[str]) -> dict[str, list[str]]:
    """Produces new dict where each key is a unique letter in the alphabet and each value is a list of the words that begin with that letter."""
    result: dict[str, list[str]] = {}
    # Initializes empty dict
    for word in words:
        first_letter = word[0].lower()
        #  Get the first letter of the word and convertx it to lowercase
        if first_letter not in result:
            result[first_letter] = []
            # Checks if first letter is not already a key in the result dict
        result[first_letter].append(word)
        # Adds word in reference to first letter
    return result


def update_attendance(attendance: dict[str, list[str]], day: str, student: str) -> None:
    # Mutates dictionary with new attendance info of student attendance and day of the week
    if day not in attendance:
        # checks if day is in attendance dict and initializes empty dict below
        attendance[day] = []
    if student not in attendance[day]:
        attendance[day].append(student)
        # Adds student to list for that day if student already not named
