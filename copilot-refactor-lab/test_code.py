import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([], []),
        ([5, -2, 0, -2, 3], [-2, -2, 0, 3, 5]),
        (["pear", "apple", "orange"], ["apple", "orange", "pear"]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_modifies_and_returns_the_original_list():
    values = [2, 1]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([-2, -3], 13),
        ([2.5, 4], 22.25),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_an_iterable():
    numbers = (number for number in range(1, 5))

    assert sum_of_squares(numbers) == 30
