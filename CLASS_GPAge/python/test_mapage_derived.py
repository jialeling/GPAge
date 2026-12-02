"""Regression test for MAPAge quantities exposed through classy."""

import unittest

from classy import Class


class TestMAPAgeDerivedParameters(unittest.TestCase):
    def test_strict_udf_shooting_results_are_queryable(self):
        cosmo = Class()
        cosmo.set(
            {
                "H0": 67.36,
                "omega_b": 0.02243,
                "omega_cdm": 0.0,
                "Omega_Lambda": 0.0,
                "A_s": 2.07e-9,
                "n_s": 0.958,
                "tau_reio": 0.051,
                "p_age": 0.9566,
                "eta1_page": 0.3673,
                "eta2_page": 0.0840,
                # In strict_udf these are shooting seeds, not sampled outputs.
                "H0tau0_page": 3.2,
                "H0taus_page": 0.06,
                "mapage_mode": "strict_udf",
                "YHe": 0.245341,
                "N_ncdm": 1,
                "m_ncdm": 0.06,
                "N_ur": 2.0328,
                "recombination": "RECFAST",
            }
        )

        try:
            cosmo.compute()
            derived = cosmo.get_current_derived_parameters(
                [
                    "H0tau0_page",
                    "H0taus_page",
                    "H0tau0_solved",
                    "H0taus_solved",
                ]
            )

            self.assertGreater(derived["H0tau0_page"], 0.0)
            self.assertGreater(derived["H0taus_page"], 0.0)
            self.assertEqual(
                derived["H0tau0_page"], derived["H0tau0_solved"]
            )
            self.assertEqual(
                derived["H0taus_page"], derived["H0taus_solved"]
            )
        finally:
            cosmo.struct_cleanup()


if __name__ == "__main__":
    unittest.main()
