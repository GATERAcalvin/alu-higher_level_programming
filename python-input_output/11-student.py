#!/usr/bin/python3
"""Module that defines the class Student with serialization support."""


class Student:
    """A student defined by a first name, a last name and an age."""

    def __init__(self, first_name, last_name, age):
        """Create a student.

        Args:
            first_name (str): the first name.
            last_name (str): the last name.
            age (int): the age.
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def to_json(self, attrs=None):
        """Return the dictionary representation of the student.

        Args:
            attrs (list): if it is a list of strings, only the attributes
                whose names are in this list are returned.
                Otherwise all attributes are returned.
        """
        if isinstance(attrs, list) and all(type(a) is str for a in attrs):
            return {a: getattr(self, a) for a in attrs if hasattr(self, a)}
        return self.__dict__

    def reload_from_json(self, json):
        """Replace all attributes of the student with those of a dictionary.

        Args:
            json (dict): attribute names mapped to their values.
        """
        for key, value in json.items():
            setattr(self, key, value)
