import numpy as np

def block_matrix(M, k):
    E = M[:k, :k]
    F = M[:k, k:]   
    G = M[k:, :k]   
    H = M[k:, k:]
    return E, F, G, H

def partitioned_inverse(M, k):
    E, F, G, H = block_matrix(M, k)
    H_inv = np.linalg.inv(H)
    M_H_inv = np.linalg.inv(E - F @ H_inv @ G)
    return np.block([
        [M_H_inv,                -M_H_inv @ F @ H_inv],
        [-H_inv @ G @ M_H_inv,   H_inv + H_inv @ G @ M_H_inv @ F @ H_inv],
    ])


def block_slogdet(M, k):
    E, F, G, H = block_matrix(M, k)
    S = E - F @ np.linalg.solve(H, G)
    sign_s, logdet_s = np.linalg.slogdet(S)
    sign_h, logdet_h = np.linalg.slogdet(H)

    return sign_s * sign_h, logdet_s + logdet_h

def bordered_inverse(A_inv, b, c):
    Ab = A_inv @ b                    # A^{-1} b, shape (n,)
    bA = b @ A_inv                    # b^T A^{-1}, shape (n,)
    s = c - b @ Ab                    # scalar Schur complement
    if abs(s) < 1e-12:
        raise ValueError("bordered matrix is singular")
    top_left = A_inv + np.outer(Ab, bA) / s
    top_right = -Ab[:, None] / s      # column, (n, 1)
    bottom_left = -bA[None, :] / s    # row, (1, n)
    return np.block([[top_left, top_right],
                     [bottom_left, np.array([[1.0 / s]])]])
