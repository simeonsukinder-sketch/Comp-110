"""EX04 - List utility functions"""

__author__ = "730772231"


def all(listx: list[int], number: int) -> bool:
    """Returns true if all #s match indicated number, False otherwise or if list empty"""
    if len(listx) == 0:
        # Checks if list is empty (length is 0)
        return False
        # Returns false immediately if list is empty

    for elem in listx:
        # Loop that iterates over each element in the list
        if elem != number:
            # Checks if element is not equal to given #
            return False
            # If not equal to number, false is returned

    return True
    # Returns true because it implies that all elements in list are equal to the given number


def max(input: list[int]) -> int:
    """Given a list of ints, it return the largest in the List."""
    if len(input) == 0:
        raise ValueError("max() arg is an empty List")
    # Error is raised in this manner if list is empty

    greatest = input[0]
    # Initializes variable to first element of list given list isn't empty
    for elem in input:
        if elem > greatest:
            greatest = elem
    # Iterates over each element in list and if given element is greater, the variable is updated to value of elem

    return greatest
    # Returns largest value from the list


def is_equal(list1: list[int], list2: list[int]) -> bool:
    """Given 2 lists of int values, returns true if every element at every index is equal in both lists"""
    if len(list1) != len(list2):
        return False
    # Checks if the lengths of the two lists are different and returns false if so

    index = 0
    # Initializes the index to 0
    while index < len(list1):
        if list1[index] != list2[index]:
            return False
            # Iterates through both lists and returns false if any elements are not equal
        index += 1
        # Moves on to the next index

    return True
    # Returns true if all things are equal in borht lists


def extend(list1: list[int], list2: list[int]) -> None:
    """Appends lists"""
    for elem in list2:
        # Loop to iterate over each element in the list
        list1.append(elem)
        # Appends each elemnt of the second list to list 1 which mutates first list
