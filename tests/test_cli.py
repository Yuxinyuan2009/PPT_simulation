import os
import sys
import pytest
from src.__main__ import main


FIXTURES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixtures')


def _fixture_path(filename: str) -> str:
    return os.path.join(FIXTURES_DIR, filename)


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
