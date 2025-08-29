"""Module for implementing linked list operations such as value retrieval, maximum value calculation, list creation, and scaling."""

from __future__ import annotations

__author__ = "730772231"


class Node:
    """A node in a singly linked list."""

    value: int
    next: Node | None

    def __init__(self, value: int, next: Node | None = None):
        """Initialize a Node with a value and an optional next node."""
        self.value = value
        self.next = next

    def __str__(self) -> str:
        """Return a string representation of the list starting from this node."""
        return f"{self.value} -> {self.next}" if self.next else f"{self.value} -> None"


def value_at(head: Node | None, index: int) -> int:
    """Return the value at the given index or raise an IndexError."""
    if head is None:
        raise IndexError("Index is out of bounds on the list.")
    if index == 0:
        return head.value
    return value_at(head.next, index - 1)


def max(head: Node | None) -> int:
    """Return the maximum value in the linked list or raise a ValueError."""
    if head is None:
        raise ValueError("Cannot call max with None")
    if head.next is None:
        return head.value
    rest_max = max(head.next)
    return head.value if head.value > rest_max else rest_max


def linkify(items: list[int]) -> Node | None:
    """Create a linked list from a list of integers."""
    if not items:
        return None
    return Node(items[0], linkify(items[1:]))


def scale(head: Node | None, factor: int) -> Node | None:
    """Return a new linked list with each value scaled by the given factor."""
    if head is None:
        return None
    return Node(head.value * factor, scale(head.next, factor))
