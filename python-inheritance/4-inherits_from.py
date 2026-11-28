#!/usr/bin/python3
"""Module that defines the function inherits_from."""


def inherits_from(obj, a_class):
    """Return True if obj is an instance of a subclass of a_class.

    Instances of a_class itself do not count.
    """
    return issubclass(type(obj), a_class) and type(obj) is not a_class
