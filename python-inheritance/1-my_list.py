#!/usr/bin/python3
"""Module that defines the class MyList."""


class MyList(list):
    """A list that can print itself sorted."""

    def print_sorted(self):
        """Print the list in ascending order, without changing it."""
        print(sorted(self))
