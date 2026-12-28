import numpy as np

import numpy as np

def inference(functions: list[str], x: float) -> float:
    if not functions:
        return x
    if functions[-1] == 'square':
        y = x ** 2
    elif functions[-1] == 'sin':
        y = np.sin(x)
    elif functions[-1] == 'cos':
        y = np.cos(x)
    elif functions[-1] == 'exp':
        y = np.exp(x)
    elif functions[-1] == 'log':
        y = np.log(x)
    else:
        raise ValueError(f"unknown function: {functions[-1]}")
    return inference(functions[:-1], y)

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    der_map = {
        'square': lambda x: 2 * x,
        'sin': lambda x: np.cos(x),
        'cos': lambda x: -np.sin(x),
        'exp': lambda x: np.exp(x),
        'log': lambda x: 1 / x,
    }

    inner = inference(functions[1:], x)
    left = der_map[functions[0]](inner)

    if len(functions) == 1:
        return left

    return left * compute_chain_rule_gradient(functions[1:], x)