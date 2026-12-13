"""Exercise 3 - start with ONE test, then grow the list.
Run:  python -m pytest test_ex3_initials.py -v"""
import pytest

from ex3_initials import initials

def test_two_names():
    assert initials("Ada Lovelace") == "A.L."
    assert initials("grace brewster hopper")== "G.B.H." 
    assert initials("  Alan   Turing ") == "A.T."       
    assert initials("Plato")== "P."
    assert initials("") or initials("   ")