import numpy as np


def effective_volatility_from_linear_sigma(sigma_path: np.ndarray, dt: float, t: float) -> float:
    """Exact integral of sigma(t)^2 on each linear step of the grid."""
    integral = 0.0
    for j in range(len(sigma_path) - 1):
        sj = sigma_path[j]
        sj1 = sigma_path[j + 1]
        integral += (dt / 3.0) * (sj * sj + sj * sj1 + sj1 * sj1)
    return float(np.sqrt(integral / t))


def simulate_terminal_prices_coupled(
    s0: float,
    r: float,
    q: float,
    sigma_path: np.ndarray,
    sigma_tilde: float,
    t: float,
    n_steps: int,
    n_paths: int,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Simulate S(T) and S_tilde(T) with shared Brownian shocks.
    """
    dt = t / n_steps
    sqrt_dt = np.sqrt(dt)

    s = np.full(n_paths, s0, dtype=float)
    s_tilde = np.full(n_paths, s0, dtype=float)

    for j in range(n_steps):
        z = rng.standard_normal(n_paths)
        sj = sigma_path[j]
        s *= np.exp((r - q - 0.5 * sj * sj) * dt + sj * sqrt_dt * z)
        s_tilde *= np.exp((r - q - 0.5 * sigma_tilde * sigma_tilde) * dt + sigma_tilde * sqrt_dt * z)

    return s, s_tilde

