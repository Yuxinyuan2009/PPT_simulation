# PPT_simulation – PPT Entanglement Test for Two‑Qubit States

This package implements the **Peres–Horodecki (PPT) criterion** to detect entanglement in two‑qubit density matrices. It supports:
- Statistical testing on random states (Hilbert‑Schmidt measure)
- Checking a single density matrix from a JSON file

## Installation

```bash
cd PPT_simulation
pip install -e .
```

## Usage

### Command line

**Statistical test mode** (default):
```bash
# Run with default settings (seed=5, trials=100000)
python -m PPT_simulation

# Custom random seed and number of trials
python -m PPT_simulation --seed 42 --trials 50000
```

**Single matrix check mode**:
```bash
# Check a specific density matrix from a JSON file
python -m PPT_simulation --check matrix.json
```

**Console script** (after installation):
```bash
PPT-sim --seed 5 --trials 100000
PPT-sim --check matrix.json
```

### Python API

```python
from PPT_simulation import check_separable, run_entanglement_test

# Check a single density matrix (4x4 complex numpy array)
is_separable = check_separable(rho)

# Run statistical test on random states
separable_count = run_entanglement_test(repeated_times=1000)
```

### JSON format for single matrix check

The JSON file for `--check` must follow this structure:
```json
{
    "real": [[r00, r01, r02, r03],
             [r10, r11, r12, r13],
             [r20, r21, r22, r23],
             [r30, r31, r32, r33]],
    "imag": [[i00, i01, i02, i03],
             [i10, i11, i12, i13],
             [i20, i21, i22, i23],
             [i30, i31, i32, i33]]
}
```

Example for a Bell state:
```json
{
    "real": [[0.5, 0, 0, 0.5],
             [0, 0, 0, 0],
             [0, 0, 0, 0],
             [0.5, 0, 0, 0.5]],
    "imag": [[0, 0, 0, 0],
             [0, 0, 0, 0],
             [0, 0, 0, 0],
             [0, 0, 0, 0]]
}
```

## Testing

Install development dependencies:
```bash
pip install pytest pytest-timeout
```

Run the test suite from the project root:
```bash
pytest tests/ -v
```

## Test Results and Conclusions

### Test Suite Overview

The test suite (`tests/test_entanglement.py`) validates all core functionality:

| Test Class | Purpose |
|------------|---------|
| `TestRandomDensityMatrix` | Verifies trace=1, Hermiticity, positivity, and reproducibility |
| `TestComputePartialTranspose` | Checks partial transpose properties and correctness |
| `TestCheckSeparable` | Validates PPT criterion on Bell state and Werner states |
| `TestRunEntanglementTest` | Ensures deterministic results with fixed random seed |


### Conclusion

✅ The package correctly implements the PPT criterion for two‑qubit systems.  
✅ All tests pass, confirming numerical stability and correctness.  
✅ The separable fraction (~24%) matches expected theoretical values.  
✅ The package provides both a command-line interface and a Python API.  
✅ Single matrix checking mode enables quick verification of arbitrary states.

## Package Structure

```
PPT_simulation/
├── PPT_simulation/
│   ├── __init__.py          # Public API export (check_separable, run_entanglement_test)
│   ├── PPT_simulation.py      # Core implementation
│   └── __main__.py          # CLI entry point (statistical test + single check)
├── tests/
│   ├── __init__.py
│   ├── test_PPT_simulation.py # Unit tests
│   └── ref_matrices.json    # Reference data for reproducibility
├── setup.py                 # Package installation
└── README.md                # This file
```

## Requirements

- Python 3.7+
- numpy >= 1.19.0
- tqdm >= 4.50.0
- pytest >= 6.0.0 (for testing)
- pytest-timeout (for testing)
