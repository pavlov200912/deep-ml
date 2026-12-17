def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    # ||y|| x cos \theta = <x, y>
    scalar = sum(x * y for x, y in zip(arrow, direction))
    d_norm = sum(x * x for x in direction) ** 0.5
    return scalar  / d_norm
