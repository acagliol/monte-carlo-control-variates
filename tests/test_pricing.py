import unittest

import numpy as np

from src.pricing import bs_call_price, control_variate_beta
from src.simulation import effective_volatility_from_linear_sigma


class TestPricingHelpers(unittest.TestCase):
    def test_bs_call_known_reference(self):
        price = bs_call_price(s0=100.0, k=100.0, r=0.05, q=0.02, sigma=0.2519258959995975, t=1.0)
        self.assertAlmostEqual(price, 11.19684561416419, places=10)

    def test_effective_vol_flat_sigma(self):
        sigma = np.full(251, 0.25)
        sigma_eff = effective_volatility_from_linear_sigma(sigma, dt=1.0 / 250.0, t=1.0)
        self.assertAlmostEqual(sigma_eff, 0.25, places=12)

    def test_beta_positive_correlation(self):
        x = np.array([1.0, 2.0, 3.0, 4.0])
        y = np.array([2.0, 4.0, 6.0, 8.0])
        beta = control_variate_beta(x, y)
        self.assertAlmostEqual(beta, 2.0, places=12)


if __name__ == "__main__":
    unittest.main()

