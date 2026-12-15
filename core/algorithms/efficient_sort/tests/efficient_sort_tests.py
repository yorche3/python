from collections import Counter
from collections.abc import Callable

import pytest

from efficient_sort import heap_sort, merge_sort, quick_sort, red_black_tree_sort
from efficient_sort.efficient_sort import (
    _append_in_order,
    _heap_build,
    _llrb_insert,
    _Node,
    _sift_down,
)


ABSENT = None

UNORDERED_INPUT = [12, 11, 13, 5, 6, 7]
UNORDERED_OUTPUT = [5, 6, 7, 11, 12, 13]
DUPLICATES_INPUT = [4, 10, 3, 5, 1, 4]
DUPLICATES_OUTPUT = [1, 3, 4, 4, 5, 10]
ALL_EQUAL_INPUT = [5, 5, 5]
ALL_EQUAL_OUTPUT = [5, 5, 5]
ASCENDING_INPUT = [1, 2, 3, 4, 5]
ASCENDING_OUTPUT = [1, 2, 3, 4, 5]
REVERSE_INPUT = [9, 8, 7, 6, 5, 4]
REVERSE_OUTPUT = [4, 5, 6, 7, 8, 9]
ODD_EVEN_INPUTS = ([3, 1, 2], [4, 2, 1, 3])
ODD_EVEN_OUTPUTS = ([1, 2, 3], [1, 2, 3, 4])
NEGATIVES_INPUT = [0, -5, 7, -2, 3]
NEGATIVES_OUTPUT = [-5, -2, 0, 3, 7]
TWO_ELEMENTS_INPUTS = ([2, 1], [1, 2], [1, 1])
TWO_ELEMENTS_OUTPUTS = ([1, 2], [1, 2], [1, 1])
REPEATED_NEGATIVES_INPUT = [-1, 0, -1]
REPEATED_NEGATIVES_OUTPUT = [-1, -1, 0]
SINGLE_EMPTY_INPUTS = ([1], [])
SINGLE_EMPTY_OUTPUTS = ([1], [])

SORT_CASES = {
    "unordered sequence": ([UNORDERED_INPUT], [UNORDERED_OUTPUT]),
    "sequence with duplicates": ([DUPLICATES_INPUT], [DUPLICATES_OUTPUT]),
    "all equal": ([ALL_EQUAL_INPUT], [ALL_EQUAL_OUTPUT]),
    "ascending": ([ASCENDING_INPUT], [ASCENDING_OUTPUT]),
    "reverse-ordered sequence": ([REVERSE_INPUT], [REVERSE_OUTPUT]),
    "odd and even sized sequences": (list(ODD_EVEN_INPUTS), list(ODD_EVEN_OUTPUTS)),
    "sequence with negatives": ([NEGATIVES_INPUT], [NEGATIVES_OUTPUT]),
    "two elements": (list(TWO_ELEMENTS_INPUTS), list(TWO_ELEMENTS_OUTPUTS)),
    "repeated negatives": ([REPEATED_NEGATIVES_INPUT], [REPEATED_NEGATIVES_OUTPUT]),
    "single element and empty": (list(SINGLE_EMPTY_INPUTS), list(SINGLE_EMPTY_OUTPUTS)),
}

SortFunction = Callable[[list[int] | None], list[int] | None]

IN_PLACE_SORTS: dict[str, SortFunction] = {"quick_sort": quick_sort, "heap_sort": heap_sort}
COPYING_SORTS: dict[str, SortFunction] = {
    "merge_sort": merge_sort,
    "red_black_tree_sort": red_black_tree_sort,
}
ALL_SORTS = {**IN_PLACE_SORTS, **COPYING_SORTS}

TREE_REFERENCE_INPUTS = {
    "left rotation": [1, 2],
    "right rotation and colors": [3, 2, 1],
    "combined rotations": [3, 1, 2],
    "propagation": [1, 2, 3, 4, 5, 6, 7],
    "reverse propagation": [7, 6, 5, 4, 3, 2, 1],
    "counts": [2, 2, 1, 3, 2],
}
HEAP_INPUTS = {
    "even size": [12, 11, 13, 5, 6, 7],
    "odd size": [3, 1, 2, 9, 4],
    "duplicates and negatives": [0, -5, 7, -2, 3, -5, 7],
}


@pytest.mark.parametrize("sort_name", ALL_SORTS)
@pytest.mark.parametrize("case_name", SORT_CASES)
def test_sort_cases(sort_name: str, case_name: str) -> None:
    sort = ALL_SORTS[sort_name]
    inputs, outputs = SORT_CASES[case_name]
    for standard_input, standard_output in zip(inputs, outputs):
        subject = list(standard_input)
        actual = sort(subject)
        assert actual == standard_output, (
            f"{sort_name} should return {standard_output!r} for {case_name} "
            f"input {standard_input!r}; got {actual!r}"
        )
        assert actual is not None and len(actual) == len(standard_input), (
            f"{sort_name} should preserve length for {case_name}"
        )
        assert Counter(actual) == Counter(standard_input), (
            f"{sort_name} should preserve frequencies for {case_name}"
        )


@pytest.mark.parametrize("sort_name", ALL_SORTS)
def test_absent_input(sort_name: str) -> None:
    sort = ALL_SORTS[sort_name]
    assert sort(ABSENT) is ABSENT, f"{sort_name} should return absent for absent input"
    for present_input in ([], [0], [-1]):
        subject = list(present_input)
        actual = sort(subject)
        assert actual is not ABSENT, (
            f"{sort_name} should distinguish absent from present {present_input!r}"
        )
        assert actual == present_input, (
            f"{sort_name} should return {present_input!r} for present {present_input!r}; got {actual!r}"
        )


@pytest.mark.parametrize("sort_name", IN_PLACE_SORTS)
@pytest.mark.parametrize("case_name", SORT_CASES)
def test_in_place_sorts_keep_identity(sort_name: str, case_name: str) -> None:
    sort = IN_PLACE_SORTS[sort_name]
    inputs, outputs = SORT_CASES[case_name]
    for standard_input, standard_output in zip(inputs, outputs):
        subject = list(standard_input)
        actual = sort(subject)
        assert actual is subject, f"{sort_name} should return the same list for {case_name}"
        assert subject == standard_output, (
            f"{sort_name} should leave the input sorted as {standard_output!r} for {case_name}"
        )


@pytest.mark.parametrize("sort_name", COPYING_SORTS)
@pytest.mark.parametrize("case_name", SORT_CASES)
def test_copying_sorts_preserve_input(sort_name: str, case_name: str) -> None:
    sort = COPYING_SORTS[sort_name]
    inputs, outputs = SORT_CASES[case_name]
    for standard_input, standard_output in zip(inputs, outputs):
        subject = list(standard_input)
        actual = sort(subject)
        assert actual is not subject, f"{sort_name} should return a new list for {case_name}"
        assert subject == standard_input, (
            f"{sort_name} should not alter its input {standard_input!r} in {case_name}"
        )
        assert actual == standard_output, (
            f"{sort_name} should return {standard_output!r} for {case_name}; got {actual!r}"
        )


def is_max_heap(arr: list[int], size: int) -> bool:
    return all(
        arr[(index - 1) // 2] >= arr[index] for index in range(1, size)
    )


def check_heap_state(label: str, arr: list[int], active: int, expected: list[int]) -> None:
    assert is_max_heap(arr, active), f"heap should keep parent >= children {label}; got {arr!r}"
    suffix = arr[active:]
    assert suffix == sorted(suffix), f"heap should keep a sorted suffix {label}; got {arr!r}"
    if active and suffix:
        assert max(arr[:active]) <= suffix[0], (
            f"heap should keep prefix <= suffix {label}; got {arr!r}"
        )
    assert Counter(arr) == Counter(expected), f"heap should preserve frequencies {label}"


@pytest.mark.parametrize("case_name", HEAP_INPUTS)
def test_heap_invariants_after_build_and_each_extraction(case_name: str) -> None:
    standard_input = HEAP_INPUTS[case_name]
    arr = list(standard_input)
    _heap_build(arr)
    check_heap_state(f"after build in {case_name}", arr, len(arr), standard_input)
    for end in range(len(arr) - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down(arr, end, 0)
        check_heap_state(f"after extraction to {end} in {case_name}", arr, end, standard_input)
    assert arr == sorted(standard_input), f"heap should end sorted in {case_name}"




def check_node(
    node: _Node | None, low: int | None, high: int | None, parent_red: bool
) -> tuple[int, int]:
    if node is None:
        return 1, 0
    assert low is None or node.key > low, f"key {node.key} should exceed ancestor bound {low}"
    assert high is None or node.key < high, f"key {node.key} should be below ancestor bound {high}"
    assert node.count > 0, f"count of key {node.key} should be positive"
    red = node.color == "red"
    assert not (red and parent_red), f"key {node.key} should not be a red node under a red parent"
    assert not (node.right is not None and node.right.color == "red"), (
        f"key {node.key} should not have a red right link"
    )
    left_height, left_total = check_node(node.left, low, node.key, red)
    right_height, right_total = check_node(node.right, node.key, high, red)
    assert left_height == right_height, f"key {node.key} should have equal black heights"
    return left_height + (0 if red else 1), left_total + right_total + node.count


@pytest.mark.parametrize("case_name", TREE_REFERENCE_INPUTS)
def test_llrb_invariants_after_each_insertion(case_name: str) -> None:
    values = TREE_REFERENCE_INPUTS[case_name]
    root: _Node | None = None
    for inserted, value in enumerate(values, start=1):
        root = _llrb_insert(root, value)
        assert root is not None, f"llrb insert should return a root in {case_name} step {inserted}"
        root.color = "black"
        assert root.color == "black", f"root should be black in {case_name} step {inserted}"
        _, total = check_node(root, None, None, False)
        assert total == inserted, (
            f"counts should sum to {inserted} in {case_name} step {inserted}; got {total}"
        )
    result: list[int] = []
    _append_in_order(root, result)
    assert result == sorted(values), f"in-order traversal should be sorted in {case_name}"
