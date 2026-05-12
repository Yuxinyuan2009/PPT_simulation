# PPT_simulation – PPT Entanglement Test for Two‑Qubit States

This package implements the **Peres–Horodecki (PPT) criterion** to detect entanglement in two‑qubit density matrices. It supports:
- Statistical testing on random states (Hilbert‑Schmidt measure)
- Checking a single density matrix from a JSON file

## Installation

```bash
pip install -e .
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

**`check_separable(rho: np.ndarray) -> bool`**
- `rho`: a 4×4 complex density matrix
- Returns `True` if the state is separable (PPT criterion satisfied), `False` if entangled

**`run_entanglement_test(repeated_times: int = 100000) -> int`**
- `repeated_times`: number of random states to simulate (default: 100000)
- Returns the count of separable states found

### JSON format for single matrix check

The density matrix is a 4×4 complex matrix in the computational basis for two-qubit systems. It is decomposed into real and imaginary parts as `ρ = real + 1j * imag`. The JSON file for `--check` must follow this structure (row-major order):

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

Example for a Bell state $\frac{1}{\sqrt{2}}(\lvert 00 \rangle + \lvert 11 \rangle)$:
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

The test suite (`tests/PPT_simulation_test.py`) validates all core functionality:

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


