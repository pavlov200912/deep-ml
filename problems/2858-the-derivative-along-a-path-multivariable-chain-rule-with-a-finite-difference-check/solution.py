import math


def path_derivative(grad_f, x, dx, y, dy, t):
    """[f_x * x'(t), f_y * y'(t), their sum] at the point (x(t), y(t)), each rounded to 4 decimals."""
    fx, fy = grad_f(x(t), y(t))
    left = fx * dx(t)
    right = fy * dy(t)
    return [round(left, 4), round(right, 4), round(left + right, 4)]


def numeric_path_derivative(f, x, y, t, h=1e-5):
    """Centered finite difference of g(t) = f(x(t), y(t)), rounded to 4 decimals."""
    num = f(x(t + h), y(t + h)) - f(x(t - h), y(t - h)) 
    if h <= 0:
        raise ValueError
    return round(num / (2 * h), 4)


def chain_rule_check(f, grad_f, x, dx, y, dy, ts, h=1e-5, tol=1e-3):
    """(max_gap, passed): the largest |chain rule - finite difference| over ts, and whether it is <= tol."""
    max_gap = -1
    if len(ts) == 0:
        raise ValueError
    for t in ts:
        path = path_derivative(grad_f, x, dx, y, dy, t)[-1]
        numeric = numeric_path_derivative(f, x, y, t, h)
        total = abs(path - numeric)
        if total > max_gap:
            max_gap = total
    return (max_gap, max_gap <= tol)

