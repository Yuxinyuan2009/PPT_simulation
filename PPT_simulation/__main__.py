import argparse
import json
import sys
import numpy as np
from PPT_simulation import run_entanglement_test, check_separable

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
        print(f"Error: file not found '{filepath}'", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: invalid JSON in '{filepath}': {e}", file=sys.stderr)
        sys.exit(1)

    try:
        rho = np.array([[complex(s) for s in row] for row in data])
    except (TypeError, ValueError) as e:
        print(f"Error: invalid matrix format, expected a 4x4 array of complex strings: {e}", file=sys.stderr)
        sys.exit(1)

    if rho.shape != (4, 4):
        print("Error: matrix must be 4x4", file=sys.stderr)
        sys.exit(1)

    trace = np.trace(rho)
    if not np.isclose(trace.real, 1.0, atol=1e-10):
        print(f"Warning: trace is {trace.real:.6f}, expected 1.0", file=sys.stderr)

    if not np.allclose(rho, rho.conj().T, atol=1e-10):
        print("Warning: matrix is not Hermitian", file=sys.stderr)

    return rho

def main():
    parser = argparse.ArgumentParser(
        description="PPT entanglement test for two-qubit states."
    )
    parser.add_argument(
        "--seed", type=int, default=5,
        help="Random seed for statistical test (default: 5)"
    )
    parser.add_argument(
        "--trials", type=int, default=100000,
        help="Number of random states to test in statistical mode (default: 100000)"
    )
    parser.add_argument(
        "--check", type=str, metavar="FILE",
        help="Check a single density matrix from a JSON file instead of running statistical test"
    )

    args = parser.parse_args()

    if args.check:
        # Single Matrix Check Mode
        rho = load_density_matrix_from_json(args.check)
        separable = check_separable(rho)
        print(f"Separable: {separable}")
        if separable:
            print("The state is separable (PPT criterion satisfied).")
        else:
            print("The state is entangled (PPT criterion violated).")
    else:
        # Statistical Test Mode (Original Functionality)
        np.random.seed(args.seed)
        separable = run_entanglement_test(repeated_times=args.trials)
        total = args.trials
        print(f"Separable states: {separable} / {total} ({separable/total:.2%})")

if __name__ == "__main__":
    main()