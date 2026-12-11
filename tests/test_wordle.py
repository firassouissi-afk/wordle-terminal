"""Tests for duplicate-aware Wordle feedback."""

import pytest

from main import evaluate_guess


def test_evaluate_guess_handles_duplicates():
    """Only available duplicate letters are marked as present."""
    assert evaluate_guess("allee", "apple") == "GY--G"


def test_evaluate_guess_marks_all_exact_letters():
    """An exact word receives all-green feedback."""
    assert evaluate_guess("crane", "crane") == "GGGGG"


def test_evaluate_guess_rejects_unequal_lengths():
    """Mismatched word sizes are rejected clearly."""
    with pytest.raises(ValueError, match="same length"):
        evaluate_guess("cat", "crane")
