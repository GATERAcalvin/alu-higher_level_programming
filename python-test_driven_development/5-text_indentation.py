#!/usr/bin/python3
"""Module 5-text_indentation.
Provides the function text_indentation(text).
It prints a text with 2 new lines after each of . ? and :
"""


def text_indentation(text):
    """Print text with 2 new lines after each ., ? and :
    No space is kept at the beginning or the end of a printed line.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    out = ""
    i = 0
    while i < len(text) and text[i] == " ":
        i += 1
    while i < len(text):
        out += text[i]
        if text[i] in ".?:":
            out += "\n\n"
            i += 1
            while i < len(text) and text[i] == " ":
                i += 1
            continue
        i += 1
    print(out.rstrip(" "), end="")
