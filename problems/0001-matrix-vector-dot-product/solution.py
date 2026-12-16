def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    row_b = []
    for row_a in a:
        value = 0
        if len(row_a) != len(b):
            return -1
        for x_a, x_b in zip(row_a, b):
            value += x_b * x_a
        row_b.append(value)
    return row_b