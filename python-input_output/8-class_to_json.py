#!/usr/bin/python3
"""Module that defines the function class_to_json."""


def class_to_json(obj):
    """Return the dictionary description of an object for JSON serialization.

    Args:
        obj: an instance of a class whose attributes are all serializable.
    """
    return obj.__dict__
