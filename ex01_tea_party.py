"""Program to help someone plan for a cozy tea party!"""

__author__ = "730772231"


def main_planner(guests: int) -> None:
    """Main function that facilitates the tea party planning and prints output."""
    print("A Cozy Tea Party for " + str(guests) + " People!")

    # To incorporate the other functions, I can set people=guests because guests is the parameter here

    # Calculate and display the number of tea bags required for tea party
    print("Tea Bags: " + str(tea_bags(people=guests)))

    # Calculate and display the number of treats required for tea party
    print("Treats: " + str(treats(people=guests)))

    # Calculate and display the cost of tea party by adding up the cost of the tea bags and treats
    print(
        "Cost: $"
        + str(
            cost(tea_count=tea_bags(people=guests), treat_count=treats(people=guests))
        )
    )
    return None


def tea_bags(people: int) -> int:
    """Function that returns number of tea bags needed in total (2 per guest)"""
    return people * 2


def treats(people: int) -> int:
    """Function that returns number of treats needed in total (1.5 treats per guest)"""
    # Multiply by 1.5 instead of 3 as we are incorporating tea_bags function
    return int(tea_bags(people=people) * 1.5)


def cost(tea_count: int, treat_count: int) -> float:
    """Function that calculates the total cost of both tea bags and treats."""
    return tea_count * 0.5 + treat_count * 0.75


if __name__ == "__main__":
    """“Enables program to run and see output of said program"""
    main_planner(guests=int(input("How many guests are attending your tea party? ")))
