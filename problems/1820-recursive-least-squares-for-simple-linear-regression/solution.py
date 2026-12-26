import numpy as np

def online_simple_regression(xs, ys):
    # return (N, 2) array of (w0, w1) after each point
    part_dot = 0
    part_norm = 0
    c_xx = 0
    c_xy = 0
    x_mean = 0
    y_mean = 0
    n = 0
    res = []
    for x, y in zip(xs, ys):
        n += 1
        dx = x - x_mean              
        x_mean += dx / n
        y_mean += (y - y_mean) / n
        c_xx += dx * (x - x_mean)    
        c_xy += dx * (y - y_mean)
        w1 = c_xy / c_xx if c_xx > 1e-12 else 0.0
        w0 = y_mean - w1 * x_mean
        res.append([w0, w1])
    return np.array(res)
