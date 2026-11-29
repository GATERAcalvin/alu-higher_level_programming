#!/usr/bin/python3
"""Module 3-say_my_name.
Provides the function say_my_name(first_name, last_name="").
It prints a sentence with a first name and a last name.
Both names must be strings.
"""


def say_my_name(first_name, last_name=""):
    """Print My name is <first_name> <last_name>.
    Both names must be strings, otherwise a TypeError is raised.
    """
    if not isinstance(first_name, str):
        raise TypeError("first_name must be a string")
    if not isinstance(last_name, str):
        raise TypeError("last_name must be a string")
    print("My name is {} {}".format(first_name, last_name))
