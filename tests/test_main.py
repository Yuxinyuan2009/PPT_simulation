import os
import sys
import json
import pytest
import numpy as np
from src.__main__ import load_density_matrix_from_json, main
from src.core import run_entanglement_test


FIXTURES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixtures')


def _fixture_path(filename: str) -> str:
    return os.path.join(FIXTURES_DIR, filename)


def _load_bell_state() -> np.ndarray:
    with open(_fixture_path('bell_state.json'), 'r') as f:
        data = json.load(f)
    return np.array([[complex(s) for s in row] for row in data])


class TestLoadDensityMatrixFromJson:
    def test_valid_bell_state(self):
        """Loading the Bell state JSON fixture should return the correct 4x4 density matrix."""
        rho = load_density_matrix_from_json(_fixture_path('bell_state.json'))
        expected = _load_bell_state()
        assert np.allclose(rho, expected, atol=1e-15)

    def test_file_not_found(self):
        """A non-existent file path should exit with code 1."""
        with pytest.raises(SystemExit) as exc:
            load_density_matrix_from_json(_fixture_path('nonexistent.json'))
        assert exc.value.code == 1

    def test_invalid_json(self):
        """Malformed JSON content should exit with code 1."""
        with pytest.raises(SystemExit) as exc:
            load_density_matrix_from_json(_fixture_path('invalid_json.json'))
        assert exc.value.code == 1

    def test_not_a_list(self):
        """A JSON object (not an array) should trigger a ValueError and exit with code 1."""
        with pytest.raises(SystemExit) as exc:
            load_density_matrix_from_json(_fixture_path('not_a_list.json'))
        assert exc.value.code == 1

    def test_wrong_shape(self):
        """A matrix that is not 4x4 should exit with code 1."""
        with pytest.raises(SystemExit) as exc:
            load_density_matrix_from_json(_fixture_path('wrong_shape.json'))
        assert exc.value.code == 1

    def test_invalid_complex_string(self):
        """A matrix entry that cannot be parsed as a complex number should exit with code 1."""
        with pytest.raises(SystemExit) as exc:
            load_density_matrix_from_json(_fixture_path('invalid_complex.json'))
        assert exc.value.code == 1

    def test_not_trace_one_issues_warning(self, capsys):
        """A valid 4x4 matrix with trace != 1 should print a warning (not exit)."""
        rho = load_density_matrix_from_json(_fixture_path('not_trace_one.json'))
        stderr = capsys.readouterr().err
        assert "Warning: trace is" in stderr

    def test_non_hermitian_issues_warning(self, capsys):
        """A valid 4x4 matrix that is not Hermitian should print a warning (not exit)."""
        rho = load_density_matrix_from_json(_fixture_path('non_hermitian.json'))
        stderr = capsys.readouterr().err
        assert "Warning: matrix is not Hermitian" in stderr


class TestMainCLI:
    def test_cli_check_valid(self, capsys, monkeypatch):
        """--check with a valid Bell state JSON should print 'Separable: False' and 'entangled'."""
        monkeypatch.setattr(sys, 'argv', ['ppt_sim', '--check', _fixture_path('bell_state.json')])
        main()
        out = capsys.readouterr().out
        assert "Separable: False" in out
        assert "entangled" in out

    def test_cli_check_file_not_found(self, capsys, monkeypatch):
        """--check with a non-existent file should print an error and exit."""
        monkeypatch.setattr(sys, 'argv', ['ppt_sim', '--check', _fixture_path('nonexistent.json')])
        with pytest.raises(SystemExit):
            main()
        err = capsys.readouterr().err
        assert "Error: file not found" in err

    def test_cli_check_invalid_json(self, capsys, monkeypatch):
        """--check with malformed JSON should print an error and exit."""
        monkeypatch.setattr(sys, 'argv', ['ppt_sim', '--check', _fixture_path('invalid_json.json')])
        with pytest.raises(SystemExit):
            main()
        err = capsys.readouterr().err
        assert "Error: invalid JSON" in err

    def test_cli_statistical(self, capsys, monkeypatch):
        """--seed and --trials should run the statistical test and print exact expected output."""
        monkeypatch.setattr(sys, 'argv', ['ppt_sim', '--seed', '0', '--trials', '50'])
        main()
        out = capsys.readouterr().out
        assert "Separable states: 11 / 50 (22.00%)" in out
