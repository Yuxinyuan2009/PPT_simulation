# PPT_simulation – PPT Entanglement Test for Two‑Qubit States

This package implements the **Peres–Horodecki (PPT) criterion** to detect entanglement in two‑qubit density matrices. It supports:
- Statistical testing on random states (Hilbert‑Schmidt measure)
- Checking a single density matrix from a JSON file

## Installation

```bash
pip install -e .
```

Install development dependencies:

```bash
pip install -r requirements/test.txt
```

## Usage

### Command line

**Arguments**:

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--seed` | int | `5` | Random seed for reproducibility in statistical test mode |
| `--trials` | int | `100000` | Number of random states to generate and test |
| `--check` | str | — | Path to a JSON file; switches to single-matrix check mode |

**Outputs**:

- **Statistical test mode** prints: `Separable states: {count} / {total} ({percentage})`
- **Single matrix check mode** prints: `Separable: {True/False}` followed by a human-readable conclusion

**Statistical test mode** (default):
```bash
# Run with default settings
python -m src

# Custom random seed and number of trials
python -m src --seed 42 --trials 50000
```

**Single matrix check mode**:
```bash
# Check a specific density matrix from a JSON file
python -m src --check matrix.json
```

**Console script** (after installation):
```bash
PPT-sim --seed 5 --trials 100000
PPT-sim --check matrix.json
```

### Python API

```python
from src import check_separable, run_entanglement_test

# Check a single density matrix (4x4 complex numpy array)
is_separable = check_separable(rho)

# Run statistical test on random states
separable_count = run_entanglement_test(repeated_times=1000)
```

**`check_separable(rho: np.ndarray) -> bool`**
- `rho`: a 4×4 complex density matrix
- Returns `True` if the state is separable (PPT criterion satisfied), `False` if entangled

**`run_entanglement_test(repeated_times: int = 100000) -> int`**
- `repeated_times`: number of random states to simulate (default: 100000)
- Returns the count of separable states found

### JSON format for single matrix check

The density matrix is a 4×4 complex matrix in the computational basis for two-qubit systems. Each element is stored as a string in `"a+bj"` format (Python complex number literal). The JSON file for `--check` must follow this structure (row-major order):

```json
[
    ["a00+b00j", "a01+b01j", "a02+b02j", "a03+b03j"],
    ["a10+b10j", "a11+b11j", "a12+b12j", "a13+b13j"],
    ["a20+b20j", "a21+b21j", "a22+b22j", "a23+b23j"],
    ["a30+b30j", "a31+b31j", "a32+b32j", "a33+b33j"]
]
```

Example for a Bell state $\frac{1}{\sqrt{2}}(\lvert 00 \rangle + \lvert 11 \rangle)$:
```json
[
    ["0.5+0j",  "0+0j",  "0+0j",  "0.5+0j"],
    ["0+0j",    "0+0j",  "0+0j",  "0+0j"  ],
    ["0+0j",    "0+0j",  "0+0j",  "0+0j"  ],
    ["0.5+0j",  "0+0j",  "0+0j",  "0.5+0j"]
]
```

## Testing

Run the test suite from the project root (dev dependencies are listed in `requirements/test.txt`):

```bash
pytest tests/ -v
```

## Test Results and Conclusions

### Test Suite Overview

The test suite (`tests/test_core.py` and `tests/test_main.py`) validates all functionality:

| Test Class | Test Count | Purpose |
|------------|-----------|---------|
| `TestRandomDensityMatrix` | 4 | Verifies trace=1, Hermiticity, positivity, and reproducibility |
| `TestComputePartialTranspose` | 3 | Double-transpose identity, product state invariance, Bell state known result |
| `TestCheckSeparable` | 2 | Validates PPT criterion on Bell state and Werner states |
| `TestRunEntanglementTest` | 1 | Ensures deterministic results with fixed random seed |
| `TestLoadDensityMatrixFromJson` | 8 | Tests JSON loading: success, file-not-found, invalid JSON, wrong shape, bad complex strings, trace warning, non-Hermitian warning |
| `TestMainCLI` | 4 | Tests CLI entry points: `--check`, error handling, and statistical mode |


### Conclusion

✅ The package correctly implements the PPT criterion for two‑qubit systems.  
✅ All tests pass, confirming numerical stability and correctness.  
✅ The separable fraction (~24%) matches expected theoretical values.  
✅ The package provides both a command-line interface and a Python API.  
✅ Single matrix checking mode enables quick verification of arbitrary states.


