import unittest
import pytest
import numpy as np
from PPT_simulation import  (
    _random_density_matrix,
    _compute_partial_transpose_first_subsystem,
    check_separable,
    run_entanglement_test,
    DIM, DIM_A, DIM_B
)

class TestRandomDensityMatrix(unittest.TestCase):
    @pytest.mark.timeout(1) # test should complete within 1 second
    def test_trace(self):
        rho = _random_density_matrix()
        trace = np.trace(rho)
        self.assertAlmostEqual(trace.real, 1, delta=1e-15)
        self.assertAlmostEqual(trace.imag, 0, delta=1e-15)
    
    @pytest.mark.timeout(1)
    def test_Hermitian(self):
        rho = _random_density_matrix()
        rho_dagger = rho.conj().T
        np.testing.assert_array_almost_equal(rho, rho_dagger, decimal=15)
    
    @pytest.mark.timeout(1)
    def test_eigenvalues(self):
        rho = _random_density_matrix()
        eigenvalues = np.linalg.eigvals(rho)
        self.assertTrue(np.all(eigenvalues.real > 0))
    

class TestComputePartialTranspose(unittest.TestCase):
    # repeated two times return to the original result
    @pytest.mark.timeout(1)
    def test_two_times(self):
        rho = _random_density_matrix()
        rho_pt = _compute_partial_transpose_first_subsystem(rho)
        rho_pt2 = _compute_partial_transpose_first_subsystem(rho_pt)
        np.testing.assert_array_almost_equal(rho, rho_pt2, decimal=15)
    
    # identity holds in partial transpose
    @pytest.mark.timeout(1)
    def test_identity(self):
        id = np.eye(DIM, dtype=complex)
        id_pt = _compute_partial_transpose_first_subsystem(id)
        np.testing.assert_array_almost_equal(id, id_pt, decimal=15)

class TestCheckSeparable(unittest.TestCase):
    @pytest.mark.timeout(1)
    def test_Bell_state(self):
        bell_state = np.array([[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 1]], dtype=complex) / 2
        self.assertFalse(check_separable(bell_state))
    
    @pytest.mark.timeout(1)
    def Werner_state(self, p: float) -> np.ndarray:
        Bell_state = np.array([[0, 0, 0, 0], [0, 1, -1, 0], [0, -1, 1, 0], [0, 0, 0, 0]], dtype=complex) / 2
        I = np.eye(4, dtype=complex)
        return p * Bell_state + (1 - p) * I / 4
    
    # For Werner state, it is separable iff p <= 1/3
    @pytest.mark.timeout(1)
    def test_Werner_state(self):
        Werner_state1 = self.Werner_state(1 / 3 - 1e-10)
        self.assertTrue(check_separable(Werner_state1))
        Werner_state2 = self.Werner_state(1 / 3 + 1e-10)
        self.assertFalse(check_separable(Werner_state2))

class TestRunEntanglementTest(unittest.TestCase):
    @pytest.mark.timeout(1)
    def test_init(self):
        result = run_entanglement_test(100)
        self.assertGreaterEqual(result, 0)
        self.assertLessEqual(result, 100)
        self.assertTrue(isinstance(result, int))


if __name__=='__main__':
    unittest.main(verbosity=2)