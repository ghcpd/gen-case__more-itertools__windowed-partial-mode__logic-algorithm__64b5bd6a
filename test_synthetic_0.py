from more_itertools import windowed


def test_windowed_single_element_windows():
    """windowed with n=1 should yield exactly one tuple per element,
    with no extra None-padded windows appended."""
    result = list(windowed([1, 2, 3, 4, 5], 1))
    expected = [(1,), (2,), (3,), (4,), (5,)]
    assert result == expected
