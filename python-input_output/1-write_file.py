#!/usr/bin/python3
"""Module that defines the function write_file."""


def write_file(filename="", text=""):
    """Write text to a UTF8 file and return the number of characters written.

    The file is created if it does not exist and overwritten if it does.
    """
    with open(filename, "w", encoding="utf-8") as f:
        return f.write(text)
