from scipy.interpolate import lagrange
import numpy as np
from matematicas.sistemas_lineales import my_gauss

def my_interp_linear(xp, x, y):
    """Interpolación lineal a trozos (satura en los extremos, como np.interp)."""
    xp = np.asarray(xp, float)
    i = np.clip(np.searchsorted(x, xp) - 1, 0, len(x) - 2)
    w = np.clip((xp - x[i]) / (x[i + 1] - x[i]), 0, 1)
    return y[i] * (1 - w) + y[i + 1] * w


def _escala(xn, xp):
    a, b = xn[0], xn[-1]
    return (xn - a) / (b - a), (np.asarray(xp, float) - a) / (b - a)


def my_vandermonde_interp(xn, yn, xp):
    """Polinomio interpolador resolviendo V c = y (nodos escalados a [0,1])."""
    xs, ps = _escala(np.asarray(xn, float), xp)
    n = len(xs)
    c = my_gauss(xs[:, None] ** np.arange(n), np.asarray(yn, float))
    return (ps[:, None] ** np.arange(n)) @ c


def my_lagrange_interp(xn, yn, xp):
    """Polinomio de Lagrange totalmente vectorizado (broadcasting)."""
    xs, ps = _escala(np.asarray(xn, float), np.atleast_1d(xp))
    n, m = len(xs), len(ps)
    mask = np.eye(n, dtype=bool)
    num = np.broadcast_to(ps[:, None, None] - xs[None, None, :], (m, n, n)).copy()
    num[:, mask] = 1.0
    den = xs[:, None] - xs[None, :]
    den[mask] = 1.0
    return np.prod(num / den[None], axis=2) @ np.asarray(yn, float)


def np_interp(xp, x, y):
    return np.interp(xp, x, y)


def scipy_lagrange(xn, yn, xp):
    xs, ps = _escala(np.asarray(xn, float), xp)
    return lagrange(xs, yn)(ps)
