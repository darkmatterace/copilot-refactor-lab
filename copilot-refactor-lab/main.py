"""Basic list sorting and numeric utility functions."""


def bubble_sort(values):
    """Sort a list in ascending order using bubble sort.

    Args:
        values: A mutable list of comparable values.

    Returns:
        The same list, sorted in ascending order.

    The function stops early when a pass makes no swaps.
    """
    # This bubble_sort function has been refactored.
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True
        if not swapped:
            break
    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    # This sum_of_squares function has been simplified.
    return sum(number * number for number in numbers)
