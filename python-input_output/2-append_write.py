#!/usr/bin/python3
"""Module that defines the function append_write."""


def append_write(filename="", text=""):
    """Append text to a UTF8 file and return the number of characters added.

    The file is created if it does not exist.
    """
    with open(filename, "a", encoding="utf-8") as f:
        return f.write(text)
