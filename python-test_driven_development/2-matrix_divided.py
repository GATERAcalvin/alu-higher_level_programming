#!/usr/bin/python3
"""Module 2-matrix_divided.
Provides the function matrix_divided(matrix, div).
It divides every element of a matrix.
The original matrix is never changed.
"""


def matrix_divided(matrix, div):
    """Return a new matrix with every element divided by div (2 decimals).
    matrix must be a list of lists of integers or floats of the same size.
    """
    msg = "matrix must be a matrix (list of lists) of integers/floats"
    if not isinstance(matrix, list):
        raise TypeError(msg)
    for row in matrix:
        if not isinstance(row, list):
            raise TypeError(msg)
        for item in row:
            if not isinstance(item, (int, float)):
                raise TypeError(msg)
    for row in matrix:
        if len(row) != len(matrix[0]):
            raise TypeError("Each row of the matrix must have the same size")
    if not isinstance(div, (int, float)):
        raise TypeError("div must be a number")
    if div == 0:
        raise ZeroDivisionError("division by zero")
    return [[round(item / div, 2) for item in row] for row in matrix]
