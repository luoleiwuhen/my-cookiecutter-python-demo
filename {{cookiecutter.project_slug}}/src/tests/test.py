"""Basic smoke tests."""
import pytest
from {{ cookiecutter.package_name }}.main import main, greet


def test_greet(capsys):
    """Test greet function."""
    greet("Alice")
    captured = capsys.readouterr()
    assert "Hello, Alice!" in captured.out