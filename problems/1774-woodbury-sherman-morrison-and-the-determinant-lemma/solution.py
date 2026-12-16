import numpy as np

def woodbury_solve(sigma_diag, X, B):
    sigma_inv = 1 / sigma_diag
    inner = np.eye(X.shape[1]) + X.T @ (sigma_inv[:, None] * X)
    left = sigma_inv[:, None] * X
    right = X.T * sigma_inv
    res = left @ np.linalg.solve(inner, right @ B)       
    return (sigma_inv * B.T).T - res


def sherman_morrison(A_inv, u, v):
    Au = A_inv @ u            # A⁻¹u,  (n,)  O(n²)
    vA = v @ A_inv            # vᵀA⁻¹, (n,)  O(n²)
    s = 1 + v @ Au
    if s == 0:
        raise ValueError
    return A_inv - np.outer(Au, vA) / s     # O(n²)

def logdet_rank_one_update(logdet_A, A_inv, u, v):
    Au = A_inv @ u            # A⁻¹u,  (n,)  O(n²)
    vA = v @ A_inv            # vᵀA⁻¹, (n,)  O(n²)
    s = 1 + v @ Au
    if s <= 0:
        raise ValueError
    return logdet_A + np.log(np.abs(s))
