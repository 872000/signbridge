"""Tests for the `learn` reference browser (digit diagrams and letter cards)."""

from signbridge.dataset import get_letter, load_alphabet
from signbridge.learn import digit_diagram, format_letter, list_letters


def test_digit_diagram_marks_extended_digits():
    # L extends thumb + index only.
    diagram = digit_diagram(get_letter("L"))
    lines = diagram.splitlines()
    assert lines[0] == "T I M R P"
    assert lines[1] == "█ █ · · ·"
    assert lines[2] == "(extended: Thumb, Index)"


def test_digit_diagram_handles_no_extended_digits():
    # S is a fist: nothing extended, and the diagram says so explicitly.
    diagram = digit_diagram(get_letter("S"))
    assert diagram.splitlines()[1] == "· · · · ·"
    assert "none" in diagram


def test_format_letter_card_and_alphabet_index():
    entry = get_letter("L")
    card = format_letter(entry)
    assert card.startswith("=== L ===")
    assert entry["description"] in card
    assert entry["practice_tip"] in card
    assert list_letters(load_alphabet()) == " ".join(
        chr(c) for c in range(ord("A"), ord("Z") + 1)
    )
