#!/usr/bin/python3
"""Module that defines the class BaseGeometry with an area method."""


class BaseGeometry:
    """A geometry class whose area is not implemented."""

    def area(self):
        """Raise an Exception, because area is not implemented."""
        raise Exception("area() is not implemented")
