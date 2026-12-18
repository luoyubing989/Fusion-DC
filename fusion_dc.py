"""Fusion and spectral data consistency from supplied priors and Jacobian."""
import numpy as np


def spectral_factors(jacobian):
    jacobian = np.asarray(jacobian, dtype=np.float64)
    if jacobian.ndim != 2 or not jacobian.size or not np.isfinite(jacobian).all():
        raise ValueError("Expected a finite, nonempty Jacobian matrix.")
    u, singular, vt = np.linalg.svd(jacobian, full_matrices=False)
    tolerance = max(jacobian.shape) * np.finfo(jacobian.dtype).eps * singular[0]
    keep = singular > tolerance
    if not keep.any():
        raise ValueError("Jacobian has no retained singular values.")
    scale = float(np.median(singular[keep] ** 2))
    return u, singular, vt, scale


def fusion_dc(jacobian, voltage, gn, mixer, alpha, beta, factors=None):
    """Return the blended prior and corrected estimate for one or more cases."""
    jacobian, voltage, gn, mixer = map(np.asarray, (jacobian, voltage, gn, mixer))
    if not 0 <= alpha <= 1 or not np.isfinite(beta) or beta <= 0:
        raise ValueError("Expected alpha in [0, 1] and finite beta > 0.")
    if gn.shape != mixer.shape or gn.ndim not in (1, 2):
        raise ValueError("GN and Mixer priors must have the same vector or batch shape.")
    prior = alpha * gn + (1 - alpha) * mixer
    estimate = prior @ jacobian.T
    if voltage.shape != estimate.shape:
        raise ValueError("Voltage dimensions do not match the given priors and Jacobian.")
    u, singular, vt, scale = spectral_factors(jacobian) if factors is None else factors
    filter_weights = singular / (singular ** 2 + beta * scale)
    corrected = prior + (((voltage - estimate) @ u) * filter_weights) @ vt
    return prior, corrected
