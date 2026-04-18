import unittest
import numpy as np
from PPT_simulation import  (
    random_density_matrix,
    compute_partial_transpose,
    check_semipositivity,
    run_entanglement_test,
    DIM, DIM_A, DIM_B
)

class TestRandomDensityMatrix(unittest.TestCase):
    def test_dim(self):
        rho = random_density_matrix()
        self.assertEqual(rho.shape, (DIM, DIM))
    
    def test_trace(self):
        rho = random_density_matrix()
        trace = np.trace(rho)
        self.assertAlmostEqual(trace.real, 1, delta=1e-15)
        self.assertAlmostEqual(trace.imag, 0, delta=1e-15)
    
    def test_Hermitian(self):
        rho = random_density_matrix()
        rho_dagger = rho.conj().T
        np.testing.assert_array_almost_equal(rho, rho_dagger, decimal=15)
    
    def test_eigenvalues(self):
        rho = random_density_matrix()
        eigenvalues = np.linalg.eigvals(rho)
        self.assertTrue(np.all(eigenvalues.real > 0))
    
    def test_deterministic_with_seed(self):
        np.random.seed(100)
        rho1 = random_density_matrix()
        np.random.seed(100)
        rho2 = random_density_matrix()
        np.testing.assert_array_almost_equal(rho1, rho2, decimal=15)

class TestComputePartialTranspose(unittest.TestCase):
    def test_dim(self):
        rho = random_density_matrix()
        rho_pt = compute_partial_transpose(rho)
        self.assertEqual(rho_pt.shape, (DIM, DIM))
    
    # repeated two times return to the original result
    def test_two_times(self):
        rho = random_density_matrix()
        rho_pt = compute_partial_transpose(rho)
        rho_pt2 = compute_partial_transpose(rho_pt)
        np.testing.assert_array_almost_equal(rho, rho_pt2, decimal=15)
    
    # identity holds in partial transpose
    def test_identity(self):
        id = np.eye(DIM, dtype=complex)
        id_pt = compute_partial_transpose(id)
        np.testing.assert_array_almost_equal(id, id_pt, decimal=15)

class TestCheckPositivity(unittest.TestCase):
    def test_identity(self):
        id = np.eye(DIM, dtype=complex)
        self.assertTrue(check_semipositivity(id))
    
    def test_negative_matrix(self):
        negative_matrix = np.array([[1, 0], [0, -1]], dtype=complex)
        self.assertFalse(check_semipositivity(negative_matrix))
    
    def test_Bell_state(self):
        bell_state = np.array([[1, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 1]], dtype=complex) / 2
        bell_state_pt = compute_partial_transpose(bell_state)
        self.assertFalse(check_semipositivity(bell_state_pt))
    
    def Werner_state(self, p: float) -> np.ndarray:
        Bell_state = np.array([[0, 0, 0, 0], [0, 1, -1, 0], [0, -1, 1, 0], [0, 0, 0, 0]], dtype=complex) / 2
        I = np.eye(4, dtype=complex)
        return p * Bell_state + (1 - p) * I / 4
    
    # For Werner state, it is separable iff p <= 1/3
    def test_Werner_state(self):
        Werner_state1 = self.Werner_state(1 / 3 - 1e-10)
        Werner_state_pt1 = compute_partial_transpose(Werner_state1)
        self.assertTrue(check_semipositivity(Werner_state_pt1))
        Werner_state2 = self.Werner_state(1 / 3 + 1e-10)
        Werner_state_pt2 = compute_partial_transpose(Werner_state2)
        self.assertFalse(check_semipositivity(Werner_state_pt2))

class TestRunEntanglementTest(unittest.TestCase):
    def test_init(self):
        result = run_entanglement_test(100)
        self.assertGreaterEqual(result, 0)
        self.assertLessEqual(result, 100)
        self.assertTrue(isinstance(result, int))
    
    def test_deterministic_with_seed(self):
        np.random.seed(50)
        result1 = run_entanglement_test(100)
        np.random.seed(50)
        result2 = run_entanglement_test(100)
        self.assertEqual(result1, result2)


if __name__=='__main__':
    unittest.main(verbosity=2)