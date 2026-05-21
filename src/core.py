import json
import sys
import numpy as np
from tqdm import tqdm

DIM = 4 # total dimension of quantum systems
DIM_A = 2 # the dimension of the first system
DIM_B = 2 # the dimension of the second system





def load_density_matrix_from_json(filepath: str) -> np.ndarray:
    """Load a density matrix from a JSON file.

    JSON format: a 4x4 array of complex strings like "a+bj".

    Example for Bell state:
    [
        ["0.5+0j", "0+0j",  "0+0j",  "0.5+0j"],
        ["0+0j",   "0+0j",  "0+0j",  "0+0j" ],
        ["0+0j",   "0+0j",  "0+0j",  "0+0j" ],
        ["0.5+0j", "0+0j",  "0+0j",  "0.5+0j"]
    ]
    """
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"file not found '{filepath}'")
    except json.JSONDecodeError as e:
        raise ValueError(f"invalid JSON in '{filepath}': {e}")

    try:
        rho = np.array([[complex(s) for s in row] for row in data])
    except (TypeError, ValueError) as e:
        raise ValueError(f"invalid matrix format, expected a 4x4 array of complex strings: {e}")

    if rho.shape != (4, 4):
        raise ValueError("matrix must be 4x4")

    trace = np.trace(rho)
    if not np.isclose(trace.real, 1.0, atol=1e-10):
        print(f"Warning: trace is {trace.real:.6f}, expected 1.0", file=sys.stderr)

    if not np.allclose(rho, rho.conj().T, atol=1e-10):
        print("Warning: matrix is not Hermitian", file=sys.stderr)

    return rho


def _random_density_matrix(dim: int = DIM) -> np.ndarray:
    '''
    return a random density matrix in Hilbert-Schmidt measure

    Parameters
    ----------
    dim: int, optional
        the dimension of the density matrix
        Default is 4 for a 2-qubit system

    Returns
    -------
    density_matrix: ndarray
        a random density matrix of shape (dim, dim)
    '''
    # 1. generate a random complex matrix in normal distribution
    gen = np.random.randn(dim, dim) + 1j * np.random.randn(dim, dim)

    # 2. use this matrix to compute density matrix
    density_matrix = gen @ gen.conj().T # A * A^dagger is positive semidefinite for any matrix A
    density_matrix = density_matrix / np.trace(density_matrix) # normalization

    return density_matrix


def _compute_partial_transpose_first_subsystem(rho: np.ndarray, dim: int = DIM, dim_a: int = DIM_A,
                               dim_b: int = DIM_B) -> np.ndarray:
    """
    Compute the partial transpose of a density matrix with respect to the first subsystem

    Parameters
    ----------
    rho: ndarray
        the density matrix to be transposed
    dim: int, optional
        the total dimension of the density matrix
        Default is 4 for a 2-qubit system
    dim_a: int, optional
        the dimension of the first subsystem
        Default is 2 for a qubit
    dim_b: int, optional
        the dimension of the second subsystem
        Default is 2 for a qubit
    
    Returns
    -------
    rho_transposed: ndarray
        the partial transpose of the input density matrix on first subsystem
    """
    rho_transposed = np.zeros((dim, dim), dtype=complex)

    for i in range(dim_a):
        for k in range(dim_a):
            rho_transposed[k * dim_b:(k + 1) * dim_b, i * dim_b:(i + 1) * dim_b] = \
                rho[i * dim_b:(i + 1) * dim_b, k * dim_b:(k + 1) * dim_b]

    return rho_transposed


def check_separable(rho: np.ndarray) -> bool:
    '''
    check if a density matrix is separable using PPT criterion

    Parameters
    ----------
    rho: ndarray
        the density matrix to be checked
    
    Returns
    -------
    is_separable: bool
        True if the state is separable according to PPT criterion, False otherwise
    '''
    rho_pt = _compute_partial_transpose_first_subsystem(rho) # compute the partial transpose of rho on the first subsystem
    eigenvalues = np.linalg.eigvalsh(rho_pt) # return the real eigenvalues of a Hermitian matrix
    # due to PPT criterion, if the partial transpose of a density matrix is positive semidefinite, then the state is separable
    return eigenvalues.min() >= 0


def run_entanglement_test(repeated_times: int = 100000):
    '''
    return the count of separable states

    Parameters
    ----------
    repeated_times: int, optional
        the number of simulations to run
        Default is 100000

    Returns
    -------
    count_separable_states: int
        the number of states that are separable according to PPT criterion among the simulated states
    '''
    count_separable_states = 0 # count of states that are separable according to PPT criterion

    for _ in tqdm(range(repeated_times), desc="Testing entanglement"): # display a progress bar
        rho = _random_density_matrix()
        if check_separable(rho):
            count_separable_states += 1
    
    return count_separable_states

