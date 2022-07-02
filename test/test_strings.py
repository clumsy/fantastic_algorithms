import pytest

from algorithms.strings.manacher import manacher


@pytest.mark.parametrize(
    "s, p",
    [
        ("a", "a"),
        ("aracecar", "racecar"),
        ("theabba", "abba"),
        ("abcdcbe", "bcdcb"),
        ("aabcbaaaaaaaaa", "aaaaaaaaa"),
    ],
)
def test_manacher(s, p):
    assert manacher(s) == p
