import argparse
import sys
import numpy as np
from .core import run_entanglement_test, check_separable, load_density_matrix_from_json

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
        try:
            rho = load_density_matrix_from_json(args.check)
        except (FileNotFoundError, ValueError) as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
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