# efficient_sort — ordenamientos por comparación (módulo 08).
#
# Especificación: 08_Efficient_Sort
#
# Contrato: una entrada ausente (None) devuelve None; una entrada vacía devuelve
# una lista vacía presente. No se lanzan excepciones para validar la entrada.
#
# Propiedad de la salida:
#   - quick_sort y heap_sort ordenan in-place y devuelven la misma lista, incluso
#     para cero o un elemento.
#   - merge_sort y red_black_tree_sort devuelven una lista nueva sin modificar la
#     entrada, incluso para cero o un elemento.
#
# Costes: quick es Hoare con pivote central, O(n log n) en promedio y O(n²) en el
# peor caso, con pila O(log n) porque solo recurre la partición menor; merge es
# O(n log n) en todos los casos, estable y con buffer auxiliar O(n); heap es
# O(n log n) con O(1) auxiliar sobre la lista mutable y construcción bottom-up
# O(n); el árbol rojo-negro LLRB 2-3 construye en O(n log(d + 1)) y emite en Θ(n)
# repitiendo el contador de cada clave.
#
# La superficie con guion bajo (_heap_build, _sift_down, _llrb_insert,
# _append_in_order, _Node) es interna: existe para que la suite verifique las
# invariantes del heap y del árbol.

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


# ===== Quick Sort: Hoare con pivote central =====

def _partition(arr: list[int], low: int, high: int) -> int:
    """Partición de Hoare; devuelve una frontera j con low <= j < high."""
    pivot = arr[low + ((high - low) >> 1)]
    i = low
    j = high
    while True:
        while i < high and arr[i] < pivot:
            i += 1
        while j > low and arr[j] > pivot:
            j -= 1
        if i >= j:
            return j
        arr[i], arr[j] = arr[j], arr[i]
        i += 1
        j -= 1


def _quick_sort_range(arr: list[int], low: int, high: int) -> None:
    """Recurre solo la partición menor e itera la mayor: pila O(log n)."""
    while low < high:
        p = _partition(arr, low, high)
        if p - low < high - p - 1:
            _quick_sort_range(arr, low, p)
            low = p + 1
        else:
            _quick_sort_range(arr, p + 1, high)
            high = p


def quick_sort(arr: list[int] | None) -> list[int] | None:
    """Ordena in-place y devuelve la misma lista."""
    if arr is None:
        return None
    if len(arr) > 1:
        _quick_sort_range(arr, 0, len(arr) - 1)
    return arr


# ===== Merge Sort: división a la mitad y fusión estable =====

def _merge(left: list[int], right: list[int]) -> list[int]:
    """Fusiona dos listas ordenadas; la izquierda gana en igualdad."""
    result: list[int] = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def _merge_sort_copy(arr: list[int]) -> list[int]:
    """Reconstruye por niveles; la copia base cubre los tamaños cero y uno."""
    if len(arr) <= 1:
        return list(arr)
    mid = len(arr) >> 1
    return _merge(_merge_sort_copy(arr[:mid]), _merge_sort_copy(arr[mid:]))


def merge_sort(arr: list[int] | None) -> list[int] | None:
    """Devuelve una lista nueva y preserva la entrada."""
    if arr is None:
        return None
    return _merge_sort_copy(arr)


# ===== Heap Sort: max-heap plano con sift_down iterativo =====

def _sift_down(arr: list[int], n: int, root: int) -> None:
    """Sift-down iterativo; requiere 0 <= root < n <= len(arr)."""
    current = root
    half = n >> 1
    while current < half:
        largest = current
        left = 2 * current + 1
        if arr[left] > arr[largest]:
            largest = left
        if left + 1 < n and arr[left + 1] > arr[largest]:
            largest = left + 1
        if largest == current:
            return
        arr[current], arr[largest] = arr[largest], arr[current]
        current = largest


def _heap_build(arr: list[int]) -> None:
    """Construcción bottom-up en O(n) sobre la lista recibida."""
    n = len(arr)
    for i in range((n >> 1) - 1, -1, -1):
        _sift_down(arr, n, i)


def heap_sort(arr: list[int] | None) -> list[int] | None:
    """Max-heap plano. Ordena in-place y devuelve la misma lista."""
    if arr is None:
        return None
    n = len(arr)
    if n <= 1:
        return arr
    _heap_build(arr)
    for last in range(n - 1, 0, -1):
        arr[0], arr[last] = arr[last], arr[0]
        _sift_down(arr, last, 0)
    return arr


# ===== Red-Black Tree Sort: LLRB 2-3 con contador =====

def _is_red(node: _Node | None) -> bool:
    """None es la hoja conceptual negra: el resultado es falso."""
    return node is not None and node.color == _RED


def _opposite(color: Literal["red", "black"]) -> Literal["red", "black"]:
    return _BLACK if color == _RED else _RED


def _rotate_left(node: _Node) -> _Node:
    """Rotación izquierda; transfiere el color del enlace y devuelve la nueva raíz."""
    child = node.right
    assert child is not None
    node.right = child.left
    child.left = node
    child.color = node.color
    node.color = _RED
    return child


def _rotate_right(node: _Node) -> _Node:
    """Rotación derecha; transfiere el color del enlace y devuelve la nueva raíz."""
    child = node.left
    assert child is not None
    node.left = child.right
    child.right = node
    child.color = node.color
    node.color = _RED
    return child


def _flip_colors(node: _Node) -> None:
    """Cambia el color del nodo y de sus dos hijos rojos."""
    node.color = _opposite(node.color)
    assert node.left is not None and node.right is not None
    node.left.color = _opposite(node.left.color)
    node.right.color = _opposite(node.right.color)


def _llrb_insert(node: _Node | None, value: int) -> _Node | None:
    """Inserta reparando con las tres reglas en orden; puede devolver raíz roja."""
    if node is None:
        return _Node(value)
    if value < node.key:
        node.left = _llrb_insert(node.left, value)
    elif value > node.key:
        node.right = _llrb_insert(node.right, value)
    else:
        node.count += 1
    root = node
    if _is_red(root.right) and not _is_red(root.left):
        root = _rotate_left(root)
    if _is_red(root.left) and _is_red(root.left.left if root.left is not None else None):
        root = _rotate_right(root)
    if _is_red(root.left) and _is_red(root.right):
        _flip_colors(root)
    return root


def _append_in_order(node: _Node | None, result: list[int]) -> None:
    """Recorre in-order y añade cada clave count veces: emisión Θ(n)."""
    if node is None:
        return
    _append_in_order(node.left, result)
    for _ in range(node.count):
        result.append(node.key)
    _append_in_order(node.right, result)


def red_black_tree_sort(arr: list[int] | None) -> list[int] | None:
    """Inserta en un LLRB con contador, recorre in-order y devuelve lista nueva."""
    if arr is None:
        return None
    root: _Node | None = None
    for value in arr:
        root = _llrb_insert(root, value)
        assert root is not None
        root.color = _BLACK
    result: list[int] = []
    _append_in_order(root, result)
    return result
