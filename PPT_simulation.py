import numpy as np

DIM = 4 # total dimension of quantum systems
DIM_A = 2 # the dimension of the first system
DIM_B = 2 # the dimension of the second system

SEED = 5

def random_density_matrix(dim: int = DIM) -> np.ndarray:
    '''
    return a random density matrix in Hilbert-Schmidt measure
    '''
    # 1. generate a random complex matrix in normal distribution
    gen = np.random.randn(dim, dim) + 1j * np.random.randn(dim, dim)

    # 2. use gen to compute density matrix
    density_matrix = gen @ gen.conj().T
    density_matrix = density_matrix / np.trace(density_matrix) # normalization

    return density_matrix


def compute_partial_transpose(rho: np.ndarray, dim: int = DIM, dim_a: int = DIM_A,
                               dim_b: int = DIM_B) -> np.ndarray:
    """
    Compute the partial transpose of a density matrix with respect to the first subsystem
    """
    rho_transposed = np.zeros((dim, dim), dtype=complex)

    for i in range(dim_a):
        for k in range(dim_a):
            rho_transposed[k * dim_b:(k + 1) * dim_b, i * dim_b:(i + 1) * dim_b] = \
                rho[i * dim_b:(i + 1) * dim_b, k * dim_b:(k + 1) * dim_b]

    return rho_transposed


def check_semipositivity(rho_pt: np.ndarray) -> bool:
    eigenvalues = np.linalg.eigvalsh(rho_pt) # return the real eigenvalues of a Hermitian matrix
    return eigenvalues.min() >= 0


def run_entanglement_test(repeated_times: int = 100000):
    '''
    return the count of separable states
    '''
    count_separable_states = 0

    for _ in range(repeated_times):
        rho = random_density_matrix()
        rho_pt = compute_partial_transpose(rho)
        if check_semipositivity(rho_pt):
            count_separable_states += 1
    
    return count_separable_states

if __name__ == "__main__":
    if SEED is not None:
        np.random.seed(SEED)
    total = 100000
    separable = run_entanglement_test(repeated_times=total)
    print(f"Separable states: {separable} / {total} ({separable/total:.2%})")
