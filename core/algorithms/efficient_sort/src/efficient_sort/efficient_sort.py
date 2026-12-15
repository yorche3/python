from __future__ import annotations

from typing import Literal


_RED: Literal["red"] = "red"
_BLACK: Literal["black"] = "black"


class _Node:
    def __init__(self, value: int) -> None:
        self.key = value
        self.count = 1
        self.color: Literal["red", "black"] = _RED
        self.left: _Node | None = None
        self.right: _Node | None = None


def quick_sort(arr: list[int] | None) -> list[int] | None:
    return None


def merge_sort(arr: list[int] | None) -> list[int] | None:
    return None


def heap_sort(arr: list[int] | None) -> list[int] | None:
    return None


def red_black_tree_sort(arr: list[int] | None) -> list[int] | None:
    return None


def _heap_build(arr: list[int]) -> None:
    return None


def _sift_down(arr: list[int], n: int, root: int) -> None:
    return None


def _llrb_insert(node: _Node | None, value: int) -> _Node | None:
    return None


def _append_in_order(node: _Node | None, result: list[int]) -> None:
    return None
