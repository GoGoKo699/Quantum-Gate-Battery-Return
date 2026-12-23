"""Finite matrix and quadrature checks for the battery return bounds."""

import numpy as np
from numpy.linalg import eigh, norm
from numpy.testing import assert_allclose, assert_
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import ai_zeros, airy

X = np.array([[0, 1], [1, 0]])
BELL = np.eye(2) / np.sqrt(2)
TOL = 2e-12


def close(actual, expected, tol=TOL):
    assert_allclose(actual, expected, atol=tol, rtol=0)


def distance(a, b):
    return norm(a - b, "nuc") / 2


def sine(length):
    return np.sqrt(2 / (length + 1)) * np.sin(
        np.pi * np.arange(1, length + 1) / (length + 1)
    )


def check_flip(m):
    """Build V in system-first order and apply it to a tagged input."""
    n = m + 1
    v = np.zeros((2, n, 2, n), complex)
    k = np.arange(m)
    v[1, k, 0, k + 1] = v[0, k + 1, 1, k] = 1
    v[0, 0, 0, 0] = v[1, m, 1, m] = 1j
    V = v.reshape(2 * n, 2 * n)
    energy = np.add.outer([0, 1], np.arange(n)).ravel()
    close(V.conj().T @ V, np.eye(2 * n))
    close(energy[:, None] * V, V * energy)

    W = np.einsum("abik,ir->arbk", v, BELL).reshape(4 * n, n)
    T = np.kron((X @ BELL).reshape(-1, 1), np.eye(n))
    angle = np.pi / (m + 2)
    close(norm(T.conj().T @ W, 2), np.cos(angle))
    b = sine(n)
    overlap = X @ np.einsum("b,abik,k->ai", b, v, b)
    close(overlap, np.cos(angle) * np.eye(2) + 1j * b[0]**2 * X)
    pure = np.outer(b, b)
    tagged = distance(W @ pure @ W.conj().T, T @ pure @ T.conj().T)
    close(tagged, np.sin(angle))
    return V, W, T, tagged


def check_witness(V, joint):
    """Trace out each subsystem on a basis for all qubit inputs."""
    m, w = 16, 7
    n, count = m + 1, m - w
    packet = sine(w)
    columns = np.zeros((n, count + 2))
    for t in range(count + 2):
        columns[t:t + w, t] = packet
    mix = columns[:, 1:-1]
    beta = mix @ mix.T / count
    close(np.trace(beta), 1)
    c = packet[:-2] @ packet[2:]
    gate = np.zeros((2, 2), complex)
    returns = []
    for i, j in np.ndindex(2, 2):
        unit = np.outer(np.eye(2)[i], np.eye(2)[j])
        out = (V @ np.kron(unit, beta) @ V.conj().T).reshape(2, n, 2, n)
        system = np.trace(out, axis1=1, axis2=3)
        battery = np.trace(out, axis1=0, axis2=2)
        close(system, (1 if i == j else c) * (X @ unit @ X))
        gate += system / 2  # Sum the four matrix units for a plus input.
        if i == j:
            shifted = columns[:, 2*i:2*i + count]
            close(battery, shifted @ shifted.T / count)
            returns.append(distance(battery, beta))
        else:
            close(battery, 0)
    error = distance(gate, np.ones((2, 2)) / 2)
    close(error, (1 - c) / 2)
    close(returns, 1 / count)
    assert_(max(error, *returns) < 0.15 < joint)
    print(f"17 levels   gate {error:.6f}   battery {max(returns):.6f}   joint floor {joint:.6f}")
    return beta


def check_compression(W, T, beta):
    A = T.conj().T @ W
    Z = W - T @ A
    Q = A.conj().T @ A
    sigma = Q @ beta @ Q
    tagged = distance(W @ beta @ W.conj().T, T @ beta @ T.conj().T)
    block = norm(Z @ beta @ A.conj().T, "nuc")
    compressed = norm(Z @ sigma, "nuc")
    leakage = np.trace(Z @ beta @ Z.conj().T).real
    levels = np.arange(len(beta))
    assert_(tagged + TOL >= block and block + TOL >= compressed)
    assert_(1 - np.trace(sigma).real <= 2 * leakage + TOL)
    assert_(levels @ (sigma - beta).diagonal().real <= 2 + TOL)

    # Compute F on the support only, so zero eigenvalues are never inverted.
    s, basis = eigh(sigma)
    keep = s > TOL
    assert_(1 < keep.sum() < len(s))
    s, basis = s[keep], basis[:, keep]
    factor = (Z @ basis) * s
    gram = factor.conj().T @ factor
    values, vecs = eigh(gram)
    root = (vecs * np.sqrt(np.maximum(values, 0))) @ vecs.conj().T
    _, eigenbasis = eigh(root / np.sqrt(np.outer(s, s)))
    columns = (basis * np.sqrt(s)) @ eigenbasis
    close(columns @ columns.conj().T, sigma)
    total = norm(columns, axis=0) @ norm(Z @ columns, axis=0)
    close(total, compressed)
    assert_(tagged + TOL >= np.sin(np.pi / (len(beta) + 1)))
    print(f"Compression   rank {len(s)}   trace norm {compressed:.8f}   ensemble {total:.8f}")


def check_mean():
    zero = ai_zeros(1)[0][0]
    scale = -2 * zero / 3
    kappa = 2 * (-zero / 3)**1.5

    def integral(order, moment):
        def integrand(x):
            value = scale**order * airy(scale * x + zero)[order]
            return x**moment * value**2
        return quad(integrand, 0, np.inf, epsabs=1e-13, epsrel=1e-13)[0]

    mass = integral(0, 0)
    mean = integral(0, 1) / mass
    derivative = np.sqrt(integral(1, 0) / mass)
    close(mean, 1)
    close(derivative, kappa)
    print(f"Airy   mean {mean:.8f}   derivative norm {derivative:.10f}")

    # Include a step crossing the cutoff and a rare, very high level.
    step = 1 / 64
    y = np.array([0, 2 - step / 2, 1e12])
    tail = (1 - y[1] / 4) / y[2]
    weights = np.array([0.75 - tail, 0.25, tail])
    close(weights @ y, 1)
    g = np.maximum(1 - y / 2, 0)

    def F(x):
        return 1 - np.maximum(1 - x / 2, 0)**2

    assert_(weights @ g >= 0.5)
    assert_(max(abs(F(y + step) - F(y) - step * g)) <= step**2 / 4 + TOL)


def check_correction():
    """Compare normalized Choi matrices in the ideal Hadamard frame."""
    H = np.diag([0, 1])
    U = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    A = U.T @ H @ U
    omega = A @ H - H @ A
    delta = np.kron(A - H, np.eye(2))
    drift = np.kron(omega, np.eye(2))
    ideal = np.outer(BELL, BELL)
    loss = delta @ ideal @ delta - (delta @ delta @ ideal + ideal @ delta @ delta) / 2
    rotation = (drift @ ideal - ideal @ drift) / 2
    assert_(norm(rotation) > 0.1)

    # Interior samples of a sine-squared packet on levels 0 through N.
    N = 512
    m2 = 4 * np.pi**2 / (3 * N**2)
    b = np.sqrt(8 / (3 * N)) * np.sin(np.pi * np.arange(1, N) / N)**2
    b = np.pad(b, 1)
    shifts = np.array([[0, 1], [-1, 0]])
    packets = np.stack([np.roll(b, shift) for shift in shifts.flat], axis=1)
    for corrected in (False, True):
        C = expm(-m2 * omega / 2) if corrected else np.eye(2)
        # Each output battery level gives one Kraus matrix.
        kraus = U.T @ (packets.reshape(-1, 2, 2) * (U @ C))
        vectors = (kraus @ BELL).reshape(-1, 4)
        choi = vectors.T @ vectors.conj()
        close(np.trace(choi), 1)
        close((choi - ideal) / m2, loss if corrected else loss + rotation, 1e-4)
    scaled = distance(choi, ideal) / m2
    close(scaled, 0.5, 1e-4)
    print(f"Hadamard   corrected Bell distance / m2 {scaled:.6f}")


if __name__ == "__main__":
    for cap in (0, 1, 2, 3, 8):
        check_flip(cap)
    V, W, T, joint = check_flip(16)
    print("Bit flip   passed spans 0, 1, 2, 3, 8, 16")
    beta = check_witness(V, joint)
    check_compression(W, T, beta)
    check_mean()
    check_correction()
    print("All checks passed")
