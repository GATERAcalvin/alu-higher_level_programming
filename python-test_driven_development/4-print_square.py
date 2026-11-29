#!/usr/bin/python3
"""Module 4-print_square.
Provides the function print_square(size).
It prints a square with the character #.
The size must be a non-negative integer.
"""


def print_square(size):
    """Print a square of size x size with the character #.
    size must be an integer >= 0, otherwise an exception is raised.
    """
    if not isinstance(size, int):
        raise TypeError("size must be an integer")
    if size < 0:
        raise ValueError("size must be >= 0")
    for _ in range(size):
        print("#" * size)
