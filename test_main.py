import pytest
from main import string_task

class Test:
    def test_structure(self):
        result = string_task("abcdef", 1, 4)
        assert result[0] == "a"
        assert result[-1] == "f"
        assert len(result) == 6
        assert result == "aedcbf"

    def test_basic(self):
        assert string_task("abcdef", 0, 2) == "cbadef"
        assert string_task("codingIsFun", 2, 100) == "conuFsIgnid"
        assert string_task("FunctionalProgramming", 2, 15) == "FuargorPlanoitcnmming"
        assert string_task("abcefghijklmnopqrstuvwxyz", 0, 20) == "vutsrqponmlkjihgfecbawxyz"
        assert string_task("abcefghijklmnopqrstuvwxyz", 5, 20) == "abcefvutsrqponmlkjihgwxyz"
