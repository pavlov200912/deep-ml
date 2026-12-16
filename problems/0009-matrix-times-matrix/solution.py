def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    C = []

    if len(a) == 0 or len(a[0]) == 0 or len(b) == 0 or len(b[0]) == 0: 
        return -1
    if len(a[0]) != len(b):
        return -1

    for row_a in a:
        C.append([sum(a * b for a, b in zip(row_a, col_b)) for col_b in zip(*b)])
    return C