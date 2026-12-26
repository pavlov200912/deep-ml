
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    scalar = sum(x_v * x_l for x_v, x_l in zip(v, L))
    norm_l_2 = sum(x_l * x_l for x_l in L)
    s = scalar / norm_l_2
    return [s * x_l for x_l in L]
