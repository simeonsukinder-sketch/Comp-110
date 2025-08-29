"""Exercise where we will continue building list utility functions!"""

__author__ = "730772231"

import pytest
from exercises.ex05.utils import only_evens, sub, add_at_index


def test_only_evens_use_case1():
    """Use cases to see if only even elems are returned from all even list"""
    assert only_evens([2, 4, 6, 8]) == [2, 4, 6, 8]
    # Only returns evens


def test_only_evens_use_case2():
    """Use cases to see if only even elems are returned from list with odd numbers too"""
    assert only_evens([2, 3, 4, 5, 6]) == [2, 4, 6]


def test_only_evens_edge_case():
    """Edge case to see what happens with empty list"""
    assert only_evens([]) == []
    # Returns empty list


def test_sub_use_case1():
    """Use cases to return the number at the given index range"""
    assert sub([2, 4, 6, 8], 1, 3) == [4, 6]
    # Returns elems in specified index


def test_sub_use_case2():
    """Use cases to return the number at the given index when start index is negative"""
    assert sub([2, 4, 6, 8], -1, 2) == [2, 4]
    # Starting index is negative so still uses that as index range


def test_sub_edge_case():
    """Edge case with index out of range"""
    assert sub([], 1, 3) == []


def test_add_at_index_use_case1():
    """Use case to see if element is added at the specified index"""
    listx = [2, 4, 6, 8]
    add_at_index(listx, 5, 2)
    assert listx == [2, 4, 5, 6, 8]


def test_add_at_index_use_case2():
    """Use case to see if element is added at the specified index in different list"""
    listy = [1, 2, 3, 5]
    add_at_index(listy, 4, 3)
    assert listy == [1, 2, 3, 4, 5]


def test_add_at_index_edge_case():
    """Edge case to bring up index error"""
    listz = [2, 4, 6, 8]
    with pytest.raises(IndexError):
        add_at_index(listz, 5, 5)
    # Index error here
