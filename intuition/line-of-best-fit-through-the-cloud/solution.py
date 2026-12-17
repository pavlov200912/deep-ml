def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    k = sum(y * x for y, x in zip(ys, xs)) / sum(x * x for y, x in zip(ys, xs))
    return k
