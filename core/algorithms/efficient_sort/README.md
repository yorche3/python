# Efficient Sort — Python

Implementación de la especificación [08_Efficient_Sort](../../../../docs/core/algorithms/08_Efficient_Sort.md) en **Python**, usando **pytest** como framework de pruebas unitarias y una **arquitectura de librería con src-layout**.

**ES:** Cuatro algoritmos de ordenamiento por comparación implementados a mano sobre listas mutables de enteros: **Quick Sort** (Hoare con pivote central), **Merge Sort** (top-down estable), **Heap Sort** (max-heap plano con `sift_down` iterativo) y **Red-Black Tree Sort** (LLRB 2-3 con contador de duplicados sobre un `_Node` propio). La entrada ausente se representa con `None`, distinta de la lista vacía `[]`.

**EN:** Four comparison-based sorting algorithms written by hand over mutable integer lists: **Quick Sort** (Hoare with a middle pivot), **Merge Sort** (stable top-down), **Heap Sort** (flat max-heap with iterative `sift_down`), and **Red-Black Tree Sort** (2-3 LLRB with duplicate counts over a custom `_Node`). Absent input is represented by `None`, distinct from the empty list `[]`.

---

## 📂 Archivos y estructura / Files & Structure

| Archivo / Directory | Propósito / Purpose |
|---|---|
| [`pyproject.toml`](pyproject.toml) | Metadatos de la librería (PEP 621), backend `hatchling` y configuración de pytest. / Library metadata (PEP 621), `hatchling` backend, and pytest configuration. |
| [`conftest.py`](conftest.py) | Añade `src/` a `sys.path` y purga `efficient_sort` de `sys.modules` antes de cada sesión. / Adds `src/` to `sys.path` and purges `efficient_sort` from `sys.modules` before each session. |
| [`.python-version`](.python-version) | Fija `3.12` para las herramientas que lo lean. / Pins `3.12` for tooling that reads it. |
| [`src/efficient_sort/__init__.py`](src/efficient_sort/__init__.py) | Exporta las cuatro funciones del contrato en `__all__`. / Exports the four contract functions in `__all__`. |
| [`src/efficient_sort/efficient_sort.py`](src/efficient_sort/efficient_sort.py) | Las cuatro funciones públicas y los helpers internos de partición, fusión, heap y LLRB. / The four public functions and the internal partition, merge, heap, and LLRB helpers. |
| [`src/efficient_sort/py.typed`](src/efficient_sort/py.typed) | Marcador de tipado estático (PEP 561). / Static typing marker (PEP 561). |
| [`tests/efficient_sort_tests.py`](tests/efficient_sort_tests.py) | Suite única: 6 grupos parametrizados que suman 93 ejecuciones. / Single suite: 6 parametrized groups totalling 93 runs. |
| [`tests/.gitkeep`](tests/.gitkeep) | Mantiene la carpeta `tests/` versionada. / Keeps the `tests/` folder tracked. |
| [`uv.lock`](uv.lock) | Lockfile de `uv` para el grupo de desarrollo; la suite no lo consume. / `uv` lockfile for the dev group; the suite does not consume it. |
| [`.gitignore`](.gitignore) | Ignora `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `*.egg-info/`, `build/`, `dist/` y `.venv/`. / Ignores `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `*.egg-info/`, `build/`, `dist/`, and `.venv/`. |
| [`README.md`](README.md) | Este documento. / This document. |

**Estructura de directorios / Directory structure:**

```text
efficient_sort/
├── .gitignore
├── .python-version
├── README.md
├── conftest.py
├── pyproject.toml
├── src/
│   └── efficient_sort/
│       ├── __init__.py
│       ├── efficient_sort.py
│       └── py.typed
├── tests/
│   ├── .gitkeep
│   └── efficient_sort_tests.py
└── uv.lock
```

> **Nota de desviación / Deviation note:**
>
> **ES:** La especificación propone `src/efficient_sort.ext` (un archivo suelto), `test/efficient_sort_test.ext` y `test/run_tests.ext`. Aquí el código vive en el paquete `src/efficient_sort/`, la suite en `tests/efficient_sort_tests.py` y **no existe `run_tests`**: pytest descubre `tests/` por `testpaths` y `*_tests.py` por `python_files` en `pyproject.toml`, y propaga al proceso cualquier fallo. El layout sigue el src-layout de paquete de [`data_structures_basics`](../data_structures_basics/) y [`numbers`](../../foundations/numbers/), que además permite declarar `py.typed`.
>
> **EN:** The specification suggests `src/efficient_sort.ext` (a single file), `test/efficient_sort_test.ext`, and `test/run_tests.ext`. Here the code lives in the `src/efficient_sort/` package, the suite in `tests/efficient_sort_tests.py`, and there is **no `run_tests`**: pytest discovers `tests/` through `testpaths` and `*_tests.py` through `python_files` in `pyproject.toml`, propagating any failure to the process. The layout follows the packaged src-layout of [`data_structures_basics`](../data_structures_basics/) and [`numbers`](../../foundations/numbers/), which also allows declaring `py.typed`.

---

## 🛠️ Enfoque y construcción / Approach & Build

**ES:** El proyecto se construyó a mano como **paquete Python estándar** (src-layout), sin generadores de andamiaje:

1. **`pyproject.toml`** (PEP 621) declara el paquete `efficient-sort` con backend `hatchling`, `requires-python >= 3.12` y sin dependencias de ejecución.
2. **pytest** se configura en el mismo archivo (`testpaths = ["tests"]`, `python_files = ["*_tests.py"]`).
3. **`conftest.py`** inserta `src/` en `sys.path` y purga `efficient_sort` de `sys.modules` para que la suite importe el estado actual del módulo sin instalación previa.
4. Las cuatro funciones del contrato y sus helpers internos viven en un único módulo `efficient_sort/efficient_sort.py`; `__init__.py` solo reexporta la superficie pública.

**EN:** The project was built by hand as a **standard Python package** (src-layout), with no scaffolding generators:

1. **`pyproject.toml`** (PEP 621) declares the `efficient-sort` package with the `hatchling` backend, `requires-python >= 3.12`, and no runtime dependencies.
2. **pytest** is configured in the same file (`testpaths = ["tests"]`, `python_files = ["*_tests.py"]`).
3. **`conftest.py`** inserts `src/` into `sys.path` and purges `efficient_sort` from `sys.modules`, so the suite imports the module's current state without prior installation.
4. The four contract functions and their internal helpers live in a single `efficient_sort/efficient_sort.py` module; `__init__.py` only re-exports the public surface.

**Combinación aplicada:** listas mutables + suite parametrizada → **1 archivo de suite × 6 grupos = 93 ejecuciones** (40 de resultado, 4 de ausencia, 20 de identidad in-place, 20 de preservación de copia, 3 de heap y 6 de árbol).

**Applied combination:** mutable lists + parametrized suite → **1 suite file × 6 groups = 93 runs** (40 result, 4 absence, 20 in-place identity, 20 copy preservation, 3 heap, and 6 tree runs).

---

## 📄 Configuración clave / Key Configuration

### `pyproject.toml` — librería + pytest

```toml
[project]
name = "efficient-sort"
version = "0.1.0"
description = "Quick sort, merge sort, heap sort and red-black tree sorting, with pytest."
readme = "README.md"
authors = [
    { name = "yorche3", email = "hyaoki123@gmail.com" }
]
requires-python = ">=3.12"
dependencies = []

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[dependency-groups]
dev = [
    "pytest>=9.2.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["*_tests.py"]
```

**ES:** El grupo `dev` declara `pytest>=9.2.0`; la suite de abajo se ejecutó con el **pytest 7.4.4** del entorno del repositorio. El código de las pruebas no usa APIs posteriores a `pytest.mark.parametrize`/`zip`, así que corre en ambas versiones; la evidencia del sprint queda registrada con la versión ejecutada.

**EN:** The `dev` group declares `pytest>=9.2.0`; the suite below ran with the repository environment's **pytest 7.4.4**. The test code uses no API newer than `pytest.mark.parametrize`/`zip`, so it runs on both versions; the sprint evidence records the executed version.

### `conftest.py` — import sin instalación

```python
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))
sys.modules.pop('efficient_sort', None)
```

**ES:** La purga de `sys.modules` evita reutilizar una copia anterior del paquete si la sesión de pytest se reutiliza; `efficient_sort` no colisiona con ningún módulo de la biblioteca estándar.

**EN:** Purging `sys.modules` avoids reusing a stale copy of the package when the pytest session is reused; `efficient_sort` does not collide with any standard-library module.

---

## 🚀 Compilación y ejecución / Build & Run

### Requisitos / Requirements

- **Python 3.12+** (`python3`).
- **pytest** (`pytest`).

```bash
python3 --version
pytest --version
```

### Verificación estática / Static check

**ES:** Python no produce un artefacto previo; la verificación estática es la compilación a *bytecode* con los avisos tratados como errores. El entorno del repositorio no tiene linters instalados (`ruff`, `flake8`, `pyflakes` y `mypy` no están disponibles), así que `py_compile` y `compileall` son el análisis ejecutado:

**EN:** Python produces no prior artifact; the static check is bytecode compilation with warnings treated as errors. The repository environment has no linters installed (`ruff`, `flake8`, `pyflakes`, and `mypy` are unavailable), so `py_compile` and `compileall` are the analysis that was run:

```bash
cd python/core/algorithms/efficient_sort
python3 -W error -m py_compile src/efficient_sort/__init__.py src/efficient_sort/efficient_sort.py tests/efficient_sort_tests.py conftest.py
python3 -m compileall -q src
```

**Salida real / Actual output:**

```text
$ python3 -W error -m py_compile src/efficient_sort/__init__.py src/efficient_sort/efficient_sort.py tests/efficient_sort_tests.py conftest.py
(exit 0, sin salida / no output)

$ python3 -m compileall -q src
(exit 0, sin salida / no output)
```

### Ejecutar las pruebas unitarias / Run tests

```bash
cd python/core/algorithms/efficient_sort
pytest
bash ../../../../scripts/data/python_test.sh
```

**Salida real / Actual output:**

```text
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-7.4.4, pluggy-1.4.0
rootdir: ~/programming_languages/python/core/algorithms/efficient_sort
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.15.1
collected 93 items

tests/efficient_sort_tests.py .......................................... [ 45%]
...................................................                      [100%]

---------- generated xml file: /tmp/tmp.I4oCethrK9/pytest-results.xml ----------
============================== 93 passed in 0.05s ==============================
Python tests: 93 passed, 0 skipped (93 total)
```

**ES:** `python_test.sh` envuelve `pytest --junitxml`, imprime la salida y resume el recuento desde el informe JUnit; devuelve el código de salida de pytest. La ejecución terminó con `exit=0`.

**EN:** `python_test.sh` wraps `pytest --junitxml`, prints the output, and summarises the count from the JUnit report; it returns pytest's exit code. The run finished with `exit=0`.

### Usar el módulo como librería / Use the module as a library

```bash
# Opción A — import directo con PYTHONPATH
PYTHONPATH=src python3 -c "
from efficient_sort import heap_sort, merge_sort, quick_sort, red_black_tree_sort
for name, sort in (('quick_sort', quick_sort), ('merge_sort', merge_sort),
                   ('heap_sort', heap_sort), ('red_black_tree_sort', red_black_tree_sort)):
    print(f'{name:22} {sort([12, 11, 13, 5, 6, 7])}  absent -> {sort(None)}')
"

# Opción B — instalación editable (PEP 660)
python3 -m pip install -e .
```

**Salida real / Actual output:**

```text
quick_sort             [5, 6, 7, 11, 12, 13]  absent -> None
merge_sort             [5, 6, 7, 11, 12, 13]  absent -> None
heap_sort              [5, 6, 7, 11, 12, 13]  absent -> None
red_black_tree_sort    [5, 6, 7, 11, 12, 13]  absent -> None
```

---

## 🧠 Algoritmos y operaciones / Algorithms & Operations

| Operación / Operation | Entrada → salida / Input → output | Complejidad / Complexity | Notas / Notes |
|---|---|---|---|
| `quick_sort` | `list[int] \| None → list[int] \| None` | $O(n \log n)$ prom. / avg, $O(n^2)$ peor / worst; pila / stack $O(\log n)$ | *In-place*: Hoare con pivote central y recursión solo en la partición menor; devuelve **la misma lista**. / In-place: Hoare with a middle pivot, recursing only on the smaller partition; returns **the same list**. |
| `merge_sort` | `list[int] \| None → list[int] \| None` | $O(n \log n)$ en todos los casos / all cases; memoria / memory $O(n)$ de pico / peak | Estable (`<=`); top-down con `slice`; devuelve **una lista nueva** y preserva la entrada. / Stable (`<=`); top-down with slicing; returns **a new list** and preserves the input. |
| `heap_sort` | `list[int] \| None → list[int] \| None` | $O(n \log n)$ peor / worst; construcción / build $O(n)$; auxiliar / auxiliary $O(1)$ | Max-heap **plano** implícito en la lista, `_sift_down` iterativo; devuelve **la misma lista**. / **Flat** implicit max-heap on the list, iterative `_sift_down`; returns **the same list**. |
| `red_black_tree_sort` | `list[int] \| None → list[int] \| None` | $O(n \log(d+1))$ inserción / insertion + $\Theta(n)$ emisión / emission; nodos / nodes $O(d)$ | LLRB 2-3 con `count` por clave; pinta la raíz de negro tras cada inserción; devuelve **una lista nueva**. / 2-3 LLRB with a per-key `count`; blackens the root after every insertion; returns **a new list**. |
| `_heap_build` *(interna / internal, superficie de prueba / test surface)* | `list[int] → None` | $O(n)$ | Construcción bottom-up *in-place*; la suite la usa para inspeccionar la propiedad de heap. / In-place bottom-up build; the suite uses it to inspect the heap property. |
| `_sift_down` *(interna / internal)* | `(list[int], int, int) → None` | $O(\log n)$ | Repara `[0, n)` desde `root`; requiere `0 <= root < n <= len(arr)`. / Restores `[0, n)` from `root`; requires `0 <= root < n <= len(arr)`. |
| `_llrb_insert` *(interna / internal)* | `(_Node \| None, int) → _Node \| None` | $O(\log(d+1))$ | Inserción LLRB completa que devuelve la raíz (posiblemente roja). / Full LLRB insertion returning the root (possibly red). |
| `_append_in_order` *(interna / internal)* | `(_Node \| None, list[int]) → None` | $\Theta(n)$ | In-order que repite cada clave `count` veces. / In-order traversal repeating each key `count` times. |

### Explicación teórica y ejemplo razonado / Theoretical explanation and worked example

**ES:** Las cuatro operaciones ordenan enteros **conservando multiplicidad** y comparten la misma distinción de propiedad: quick y heap son *in-place* (misma lista, misma identidad), merge y rojo-negro devuelven un contenedor nuevo sin tocar el de entrada. Los helpers internos existen para poder verificar invariantes estructurales desde la suite (Vía A) y no forman una API pública adicional.

**EN:** All four operations sort integers while **preserving multiplicity** and share the same ownership split: quick and heap are *in-place* (same list, same identity); merge and red-black return a new container without touching the input. The internal helpers exist so the suite can verify structural invariants (Path A) and do not form an extra public API.

#### Quick Sort (Hoare con pivote central / Hoare with a middle pivot)

**ES:** La idea es **separar antes de ordenar**: elegir un pivote y dejar a su izquierda lo que no es mayor y a su derecha lo que no es menor, sin fijar el pivote en su posición final. Los punteros `i` y `j` avanzan hasta cruzarse; el valor `j` es una **frontera** (`low <= j < high`), no la posición definitiva del pivote. Ambos índices se mueven tras cada intercambio, aunque los valores sean iguales, y por eso una entrada con todos los elementos iguales no degenera: tras el cruce se ordenan dos mitades equilibradas. `_quick_sort_range` **itera** la partición mayor y **recursa** solo la menor, de modo que cada llamada pendiente cubre como mucho la mitad del rango anterior; la pila queda acotada a $O(\log n)$ y la terminación es inmediata cuando `low >= high`. El coste sigue siendo el clásico de comparaciones: $O(n \log n)$ de media con pivote central y $O(n^2)$ si el pivote cae sistemáticamente en un extremo, sin memoria auxiliar fuera de la pila.

**EN:** The idea is **separate before sorting**: pick a pivot, leave everything not greater on its left and everything not smaller on its right, without pinning the pivot to its final slot. Pointers `i` and `j` move inward until they cross; `j` is a **boundary** (`low <= j < high`), not the pivot's final position. Both indices advance after every swap even when values are equal, so an all-equal input does not degenerate: the crossing yields two balanced halves. `_quick_sort_range` **iterates** the larger partition and **recurses** only the smaller one, so each pending call covers at most half of the previous range; the stack is bounded by $O(\log n)$ and termination is immediate once `low >= high`. Cost remains the classic comparison bound: $O(n \log n)$ on average with a middle pivot and $O(n^2)$ when the pivot consistently lands at an extreme, with no auxiliary memory beyond the stack.

**Ejemplo / Example** — `quick_sort([2, 3, 1])`:

- `_partition(arr, 0, 2)`: `pivot = arr[0 + (2 >> 1)] = arr[1] = 3`.
- `i` avanza hasta `1` (`arr[1] = 3` no es menor que el pivote); `j` se queda en `2` (`arr[2] = 1` no es mayor).
- `i < j` → intercambio `arr[1] ↔ arr[2]` → `[2, 1, 3]`, luego `i = 2`, `j = 1`.
- `i >= j` → devuelve la frontera `p = 1`; el subrango `[0, 1]` se ordena recursivamente y `[2, 2]` ya es trivial → `[1, 2, 3]`.
- **ES:** El pivote `3` no quedó "colocado" en la frontera: por eso la recursión usa `[low, p]` y `[p+1, high]` y no `p-1`/`p+1`.
- **EN:** Pivot `3` was not "placed" at the boundary: that is why the recursion uses `[low, p]` and `[p+1, high]` rather than `p-1`/`p+1`.

#### Merge Sort (top-down estable / stable top-down)

**ES:** La idea es **ordenar antes de unir**: dividir por la mitad hasta listas de tamaño cero o uno —que ya están ordenadas— y fusionar dos tramos ordenados tomando siempre la cabeza menor. El desempate `left[i] <= right[j]` da prioridad a la izquierda, lo que conserva el orden relativo de los duplicados (**estabilidad**). La invariante de `_merge` es que la lista construida contiene exactamente los elementos ya consumidos, en orden; cuando uno de los dos tramos se agota, sus restos se copian tal cual. La recursión baja $\lceil \log_2 n \rceil$ niveles y en cada uno se procesan $n$ elementos, de donde salen $O(n \log n)$ comparaciones en todos los casos. El caso base devuelve `list(arr)`, una copia, para que ninguna llamada devuelva el contenedor del llamador: la entrada nunca se muta, ni siquiera para `[]` o `[1]`.

**EN:** The idea is **sort before joining**: split by halves down to zero- or one-element lists —already sorted— and merge two sorted runs always taking the smaller head. The `left[i] <= right[j]` tie-break favours the left run, preserving the relative order of duplicates (**stability**). The invariant of `_merge` is that the built list holds exactly the already-consumed elements in order; once one run is exhausted, the rest is copied verbatim. The recursion descends $\lceil \log_2 n \rceil$ levels, scanning $n$ elements per level: $O(n \log n)$ comparisons in every case. The base case returns `list(arr)`, a copy, so no call returns the caller's container: the input is never mutated, not even for `[]` or `[1]`.

**Ejemplo / Example** — `merge_sort([4, 1, 3, 2])`:

- División: `[4, 1]` → `[1, 4]` y `[3, 2]` → `[2, 3]`.
- `_merge([1, 4], [2, 3])`: `1 <= 2` → `1`; `4 <= 2` no → `2`; `4 <= 3` no → `3`; se agota la derecha y `result.extend` añade `4` → `[1, 2, 3, 4]`.
- **ES:** La entrada `[4, 1, 3, 2]` sigue intacta tras la llamada; los tests de copia lo comprueban.
- **EN:** The input `[4, 1, 3, 2]` stays intact after the call; the copying tests check it.

#### Heap Sort (max-heap plano / flat max-heap)

**ES:** La idea es **conservar solo el orden necesario**: no hacer comparaciones globales, sino mantener el máximo en la raíz de un árbol binario completo representado implícitamente en la lista (hijos de `i` en `2i+1` y `2i+2`, padre de `i` en `(i-1)//2`). Construir el montículo de abajo arriba con `_sift_down` cuesta $O(n)$, no $O(n \log n)$, porque la mayoría de los nodos están en el fondo y descienden poco. En cada extracción se intercambia la raíz con el último elemento activo y se repara el prefijo; la invariante es doble: `[0, active)` es un max-heap, `[active, n)` está ordenado y todo valor del prefijo es $\le$ todo valor del sufijo. El bucle desciende `active` hasta `1`, así que termina tras $n-1$ extracciones de coste $O(\log n)$: $O(n \log n)$ en total, con $O(1)$ auxiliar porque solo se usan índices y un intercambio. `_sift_down` es iterativo para no añadir pila recursiva.

**EN:** The idea is **retain only the needed order**: no global comparisons, just keep the maximum at the root of a complete binary tree implicitly stored in the list (children of `i` at `2i+1` and `2i+2`, parent of `i` at `(i-1)//2`). Building bottom-up with `_sift_down` costs $O(n)$, not $O(n \log n)$, because most nodes sit at the bottom and descend little. Every extraction swaps the root with the last active element and repairs the prefix; the invariant is twofold: `[0, active)` is a max-heap, `[active, n)` is sorted, and every prefix value is $\le$ every suffix value. The loop lowers `active` down to `1`, so it ends after $n-1$ extractions costing $O(\log n)$ each: $O(n \log n)$ overall, with $O(1)$ auxiliary because only indices and one swap are used. `_sift_down` is iterative to avoid adding recursive stack.

**Ejemplo / Example** — `heap_sort([2, 1, 3])`:

- `_heap_build([2, 1, 3])`: `n = 3`, único nodo interno `i = 0`; `3 > 2` → intercambio → `[3, 1, 2]`.
- `last = 2`: intercambio raíz/último → `[2, 1, 3]`; `_sift_down(arr, 2, 0)` compara `2 >= 1` y deja `[2, 1 | 3]`.
- `last = 1`: intercambio `arr[0] ↔ arr[1]` → `[1 | 2, 3]`.
- **ES:** El sufijo `[3]` y luego `[2, 3]` queda ordenado y el prefijo activo conserva padre $\ge$ hijos en cada paso.
- **EN:** The suffix `[3]` and then `[2, 3]` stays sorted and the active prefix keeps parent $\ge$ children at every step.

#### Red-Black Tree Sort (LLRB 2-3 con contador / 2-3 LLRB with counts)

**ES:** La idea es **ordenar enlaces sin formar una cadena**: un ABB de búsqueda se degrada a lista si las claves llegan ordenadas; el LLRB 2-3 usa enlaces rojos inclinados a la izquierda para representar nodos de 2 y 3 claves y reparte altura en $O(\log(d+1))$ para $d$ claves distintas. Cada inserción desciende comparando `value` con `node.key`; en igualdad **no crea nodo**, incrementa `node.count`, y así guarda la multiplicidad sin duplicar estructura. Al volver, repara en tres pasos: rotar a la izquierda si el enlace derecho es rojo y el izquierdo negro; rotar a la derecha si izquierdo e izquierdo-izquierdo son rojos; invertir colores si ambos hijos son rojos. La función pública pinta la raíz de negro tras cada inserción completa. La emisión in-order repite cada clave `count` veces, en $\Theta(n)$ para $n$ elementos. Los nodos son propios (`_Node` con `key`, `count`, `color`, `left`, `right`) y no se importa ningún nodo de biblioteca.

**EN:** The idea is **order links without forming a chain**: a plain BST degrades to a list when keys arrive sorted; the 2-3 LLRB uses left-leaning red links to represent 2- and 3-key nodes and spreads height over $O(\log(d+1))$ for $d$ distinct keys. Every insertion descends comparing `value` with `node.key`; on equality it **creates no node**, incrementing `node.count`, so multiplicity is stored without duplicating structure. On the way back it repairs in three steps: rotate left if the right link is red and the left is black; rotate right if left and left-left are red; flip colours if both children are red. The public function blackens the root after every completed insertion. In-order emission repeats each key `count` times, in $\Theta(n)$ for $n$ elements. Nodes are custom (`_Node` with `key`, `count`, `color`, `left`, `right`) and no library node is imported.

**Ejemplo / Example** — `red_black_tree_sort([2, 2, 1, 3, 2])`, insertando en orden:

| Inserción / Insertion | Raíz / Root | Hijos / Children | `count` de la raíz / root `count` |
|:--:|---|---|:--:|
| `2` | `2` negro / black | — | 1 |
| `2` | `2` negro / black | — | 2 |
| `1` | `2` negro / black | `1` rojo / red, — | 2 |
| `3` | `2` negro / black | `1` rojo / red, `3` rojo / red | 2 |
| `2` | `2` negro / black | `1` negro / black, `3` negro / black | 3 |

**ES:** La última inserción solo incrementa el contador; la inversión de colores previa deja la raíz negra con dos hijos negros. El recorrido in-order produce `[1, 2, 2, 2, 3]`, con la clave `2` repetida tres veces por su `count`.

**EN:** The last insertion only increments the counter; the earlier colour flip leaves a black root with two black children. The in-order traversal yields `[1, 2, 2, 2, 3]`, with key `2` repeated three times by its `count`.

---

## 🧩 Decisiones de diseño / Design decisions

| Decisión / Decision | Alternativa considerada / Alternative | Razón / Reason |
|---|---|---|
| Partición de **Hoare** con pivote central y frontera `j` | Lomuto con el pivote en su posición final | Hoare hace menos intercambios y, con pivote central, una entrada ya ordenada o invertida no cae en el peor caso tan fácilmente; el contrato del módulo usa `[low, p]`/`[p+1, high]`, coherente con la frontera. / Hoare performs fewer swaps and, with a middle pivot, already-sorted or reversed input does not hit the worst case so easily; the module contract uses `[low, p]`/`[p+1, high]`, consistent with the boundary. |
| Recursión solo en la **partición menor**, iteración en la mayor | Recursión en ambas mitades | Acota la pila a $O(\log n)$ sin cambiar el coste temporal; el lector ve por qué quicksort no necesita $O(n)$ de pila. / Bounds the stack to $O(\log n)$ without changing time cost; the reader sees why quicksort needs no $O(n)$ stack. |
| Merge **top-down** con `slice` y `_merge` que construye listas | Merge bottom-up con buffer reutilizado | El esquema top-down es el del pseudocódigo y hace explícito que la entrada no se toca; el pico de memoria sigue siendo $O(n)$ y la estabilidad se lee en `<=`. / The top-down scheme matches the pseudocode and makes input preservation explicit; peak memory is still $O(n)$ and stability is visible in `<=`. |
| Heap **plano** sobre la propia lista, sin objetos `Node` | Montículo con nodos enlazados y punteros padre/hijo | El acceso por índice es $O(1)$ y evita $O(n)$ punteros; $O(1)$ auxiliar y `_sift_down` iterativo cumplen la preferencia del contrato. / Indexed access is $O(1)$ and avoids $O(n)$ pointers; $O(1)$ auxiliary and iterative `_sift_down` meet the contract's preference. |
| LLRB 2-3 con **contador** por clave | Rojo-negro convencional con enlace al padre | Sin puntero al padre las rotaciones son locales y la estructura queda acíclica; el contador evita nodos duplicados y permite emitir en $\Theta(n)$. / Without parent pointers rotations are local and the structure stays acyclic; the counter avoids duplicate nodes and permits $\Theta(n)$ emission. |
| Helpers internos con prefijo `_` accedidos por la suite (Vía A) | Helpers públicos de paso e inspección (Vía B) | El contrato admite ambas vías; con Vía A no se amplía la API pública y los tests verifican invariantes directamente sobre `_Node` y los procedimientos. / The contract allows both paths; Path A does not widen the public API and tests verify invariants directly on `_Node` and the procedures. |
| `None` como ausencia nativa | Centinela numérico (`-1`), `Option`/`Maybe` o excepción | `None` no colisiona con `[]`, `[0]` ni `[-1]` y Python lo distingue sin envoltorio; la Fase 1 no adopta `Option` por estilo. / `None` does not collide with `[]`, `[0]`, or `[-1]` and Python distinguishes it without a wrapper; Phase 1 does not adopt `Option` stylistically. |

---

## 🔀 Adaptaciones idiomáticas / Idiomatic adaptations

| Especificación / Specification | Adaptación / Adaptation | Justificación / Justification |
|---|---|---|
| `absent` como entrada y salida | `None` | Python distingue `None` de `[]`, `[0]` y `[-1]` sin envoltorio; no hace falta `Option`/`Maybe` ni centinela, y no se lanzan excepciones de validación. / Python distinguishes `None` from `[]`, `[0]`, and `[-1]` without a wrapper; no `Option`/`Maybe` or sentinel is needed, and no validation exceptions are raised. |
| `src/efficient_sort.ext` | Paquete `src/efficient_sort/` con `__init__.py`, módulo y `py.typed` | Permite reexportar la superficie pública y declarar tipado (PEP 561), igual que las bases del lenguaje. / Allows re-exporting the public surface and declaring typing (PEP 561), as in the language references. |
| `test/efficient_sort_test.ext` + `test/run_tests.ext` | `tests/efficient_sort_tests.py` sin runner manual | pytest descubre `testpaths` y `*_tests.py` desde `pyproject.toml`; el script oficial añade el informe JUnit y propaga el código de salida. / pytest discovers `testpaths` and `*_tests.py` from `pyproject.toml`; the official script adds the JUnit report and propagates the exit code. |
| `quick_sort_help`, `partition`, `merge`, `sift_down` con nombres del pseudocódigo | `_quick_sort_range`, `_partition`, `_merge`, `_sift_down` | El guion bajo marca la superficie interna que la Vía A permite inspeccionar sin ampliar la API pública; el nombre indica el rango o el paso concreto. / The underscore marks the internal surface Path A may inspect without widening the public API; the name states the range or the specific step. |
| `result[k] = ...` en `merge` | `result.append(...)` + `extend` de restos | `append` mantiene el mismo orden y estabilidad sin reservar y rellenar una secuencia de tamaño fijo; el coste amortizado es $O(1)$ por elemento. / `append` keeps the same order and stability without allocating and filling a fixed-size sequence; amortised cost is $O(1)$ per element. |
| `if left < n - 1` en `sift_down` | `if left + 1 < n` | Es la misma condición escrita sin una resta que podría confundirse; evita acceder al hijo derecho fuera del rango activo. / The same condition written without a subtraction that could be misread; it avoids accessing the right child outside the active range. |
| `color` como enumeración teórica | `Literal["red", "black"]` con constantes `_RED`/`_BLACK` | El tipo `Literal` documenta los dos valores y `_opposite` centraliza el cambio; no se importa ninguna enumeración externa. / The `Literal` type documents the two values and `_opposite` centralises the switch; no external enumeration is imported. |
| Validación de helpers indexados devolviendo `absent` | Helpers `_`-prefijados sin validación pública de límites | No hay superficie pública indexada: `quick_sort` y `heap_sort` fijan los límites antes de llamarlos, y la suite los llama con precondiciones documentadas; no existe una llamada pública inválida que devolver. / There is no public indexed surface: `quick_sort` and `heap_sort` fix the bounds before calling them, and the suite calls them under documented preconditions; there is no invalid public call to answer. |
| `copy_sequence` y `sequence(size, 0)` del pseudocódigo | `list(...)` y listas construidas con `append`/`extend` | En Python la copia es `list(...)` y la lista crece por `append`; el comportamiento observable (contenedor nuevo, contenido ordenado) coincide. / In Python copying is `list(...)` and lists grow through `append`; observable behaviour (new container, sorted contents) matches. |

---

## 🚨 Indicadores de fallo / Failure indicators

| Operación / Operation | Situación de fallo / Failure situation | Indicador / Indicator | Ejemplo / Example |
|---|---|---|---|
| `quick_sort` | Entrada ausente / Absent input | `None` | `quick_sort(None) is None` → `True` |
| `merge_sort` | Entrada ausente / Absent input | `None` | `merge_sort(None) is None` → `True` |
| `heap_sort` | Entrada ausente / Absent input | `None` | `heap_sort(None) is None` → `True` |
| `red_black_tree_sort` | Entrada ausente / Absent input | `None` | `red_black_tree_sort(None) is None` → `True` |
| Las cuatro / All four | Entrada presente vacía, `[0]` o `[-1]` | **Ninguno**: devuelven el contenedor ordenado, no `None` | `merge_sort([]) == []`; `quick_sort([-1]) == [-1]` |
| Las cuatro / All four | Éxito o fallo por código numérico o booleano | No aplica / Not applicable: no hay códigos de éxito | — |

**ES:** `None` es el único indicador de ausencia y es **distinto** de una salida vacía presente; no se lanzan excepciones para validar la entrada ni se usan `-1` o valores booleanos como resultado. Como el lenguaje distingue `None` de `[]` sin envoltorio, no se adopta `Option`/`Maybe` por restricción.

**EN:** `None` is the only absence indicator and is **distinct** from a present empty output; no exceptions validate input and no `-1` or boolean values are used as results. Because the language distinguishes `None` from `[]` without a wrapper, no `Option`/`Maybe` is adopted by language restriction.

---

## ✅ Cobertura de pruebas / Test coverage

**ES:** Trazabilidad `unidad/variante → casos aplicables → grupo lógico → archivo/suite → runner`: las cuatro operaciones del contrato comparten los 10 casos de ordenamiento, pero solo las variantes *in-place* comparten los de identidad y solo las variantes de copia comparten los de preservación. Todos los grupos viven en `tests/efficient_sort_tests.py` y los ejecuta pytest (runner `pytest`, invocado también por `scripts/data/python_test.sh`), que propaga cualquier fallo al proceso.

**EN:** `unit/variant → applicable cases → logical group → file/suite → runner` traceability: the four contract operations share the 10 sorting cases, but only the *in-place* variants share the identity cases and only the copying variants share the preservation cases. All groups live in `tests/efficient_sort_tests.py` and are run by pytest (runner `pytest`, also invoked by `scripts/data/python_test.sh`), which propagates any failure to the process.

| Caso de la especificación / Specification case | Cubierto / Covered | Prueba / Test | Notas / Notes |
|---|:--:|---|---|
| Secuencia desordenada `[12, 11, 13, 5, 6, 7]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | `test_sort_cases`, 4 algoritmos: orden, longitud y `Counter`. / 4 algorithms: order, length, and `Counter`. |
| Secuencia con duplicados `[4, 10, 3, 5, 1, 4]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | Comprueba multiplicidad con `Counter`. / Checks multiplicity with `Counter`. |
| Todos iguales `[5, 5, 5]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | Hoare no degenera con iguales. / Hoare does not degenerate on equals. |
| Ascendente `[1, 2, 3, 4, 5]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | Entrada aislada por `list(...)`. / Input isolated via `list(...)`. |
| Inversa `[9, 8, 7, 6, 5, 4]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | — |
| Tamaño impar y par `[3, 1, 2]`, `[4, 2, 1, 3]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | Dos entradas por caso. / Two inputs per case. |
| Con negativos `[0, -5, 7, -2, 3]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | Orden numérico completo, no por valor absoluto. / Full numeric order, not by absolute value. |
| Dos elementos `[2, 1]`, `[1, 2]`, `[1, 1]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | Tres entradas por caso. / Three inputs per case. |
| Negativos repetidos `[-1, 0, -1]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | — |
| Un solo elemento y vacía `[1]`, `[]` | Sí / Yes | `tests/efficient_sort_tests.py:76-93` | También cubierto por los grupos de propiedad. / Also covered by the ownership groups. |
| Entrada ausente, distinta de vacío / Absent input, distinct from empty | Sí / Yes | `tests/efficient_sort_tests.py:96-108` | `test_absent_input`: `None → None` y distinción de `[]`, `[0]`, `[-1]`. / `None → None` and distinction from `[]`, `[0]`, `[-1]`. |
| Ordenamiento y propiedad *in-place* / In-place sorting and ownership | Sí / Yes | `tests/efficient_sort_tests.py:111-122` | `test_in_place_sorts_keep_identity`: quick y heap devuelven `actual is subject`. / quick and heap return `actual is subject`. |
| Ordenamiento y propiedad de copia / Copying sorting and ownership | Sí / Yes | `tests/efficient_sort_tests.py:125-139` | `test_copying_sorts_preserve_input`: merge y rojo-negro devuelven lista nueva e intacta la entrada. / merge and red-black return a new list and keep the input intact. |
| Heap: padre $\ge$ hijos tras construir y tras cada extracción, sufijo ordenado y prefijo $\le$ sufijo, tamaños par e impar / Heap invariants after build and each extraction | Sí / Yes | `tests/efficient_sort_tests.py:159-169` | `test_heap_invariants_after_build_and_each_extraction` con `is_max_heap` (`142-145`) y `check_heap_state` (`148-156`); entradas `HEAP_INPUTS` (par, impar, duplicados y negativos). / With `is_max_heap` and `check_heap_state`; inputs from `HEAP_INPUTS` (even, odd, duplicates and negatives). |
| Árbol: orden ABB con límites, raíz negra, sin rojo-rojo, igual altura negra, contadores y ausencia de enlaces rojos derechos tras **cada** inserción / Tree invariants after **each** insertion | Sí / Yes | `tests/efficient_sort_tests.py:193-208` | `test_llrb_invariants_after_each_insertion` con `check_node` (`174-190`); suma de contadores igual al número de inserciones. / With `check_node`; count sum equals insertion count. |
| Referencias pequeñas del árbol `[1, 2]`, `[3, 2, 1]`, `[3, 1, 2]`, `[1..7]`, inversa y `[2, 2, 1, 3, 2]` | Sí / Yes | `tests/efficient_sort_tests.py:193-208` | `TREE_REFERENCE_INPUTS` (`61-68`): rotación izquierda, derecha y colores, rotaciones combinadas, propagación, inversa y contadores. / Left rotation, right and colours, combined rotations, propagation, reverse and counts. |
| Inspección / extras (Vía A) | Sí / Yes | `tests/efficient_sort_tests.py:7-13` | Importa `_heap_build`, `_sift_down`, `_llrb_insert`, `_append_in_order` y `_Node` directamente del módulo. / Imports `_heap_build`, `_sift_down`, `_llrb_insert`, `_append_in_order`, and `_Node` directly. |

**ES:** Los 6 grupos (4 de comportamiento + heap + árbol) suman **93 ejecuciones**: 40 de `test_sort_cases`, 4 de `test_absent_input`, 20 de identidad *in-place*, 20 de preservación de copia, 3 de heap y 6 de árbol. Un caso de la especificación puede corresponder a varias ejecuciones (por algoritmo o por entrada) y varias aserciones dentro de una misma ejecución; los contadores no tienen por qué coincidir con el número de filas de la especificación.

**EN:** The 6 groups (4 behaviour + heap + tree) total **93 runs**: 40 from `test_sort_cases`, 4 from `test_absent_input`, 20 in-place identity, 20 copy preservation, 3 heap, and 6 tree. One specification case may map to several runs (per algorithm or per input) and several assertions inside one run; the counts need not match the number of specification rows.

---

## ⚠️ Limitaciones conocidas / Known limitations

| Limitación / Limitation | Impacto / Impact | Alternativa o plan / Workaround or plan |
|---|---|---|
| Quick Sort mantiene su peor caso $O(n^2)$ | Entradas adversariales que sitúen el pivote central siempre en un extremo | Es el coste propio del algoritmo en el contrato; merge sort ofrece $O(n \log n)$ garantizado. / This is the algorithm's own cost in the contract; merge sort offers a guaranteed $O(n \log n)$. |
| Python no garantiza *tail-call optimization* | Recursión real en quick (partición menor), merge (mitades) y LLRB (altura) | La profundidad es $O(\log n)$ o $O(\log(d+1))$, muy por debajo del límite de recursión para tamaños razonables. / Depth is $O(\log n)$ or $O(\log(d+1))$, far below the recursion limit for reasonable sizes. |
| El heap implementado solo ordena; no expone una cola de prioridad | Insertar o extraer por prioridad fuera del ordenamiento | El contrato de 08 deja la cola de prioridad como referencia futura; `_sift_down` es su base. / The 08 contract leaves the priority queue as a future reference; `_sift_down` is its basis. |
| El rojo-negro no implementa borrado balanceado | Eliminar claves manteniendo invariantes | Fuera del alcance de 08; se documenta como referencia futura. / Out of scope for 08; documented as a future reference. |
| Memoria auxiliar de `merge_sort` | Pico $O(n)$ y asignaciones acumuladas $O(n \log n)$ por los `slice` | Cumple la cota del contrato; una variante bottom-up con buffer único reduciría las asignaciones sin cambiar el pico. / Meets the contract bound; a bottom-up variant with a single buffer would reduce allocations without changing the peak. |

---

## 📝 Notas de implementación / Implementation Notes

**ES:**

- **Mutabilidad y propiedad:** las listas de Python son mutables. `quick_sort` y `heap_sort` intercambian elementos en la lista recibida y devuelven **esa misma referencia**; `merge_sort` y `red_black_tree_sort` construyen listas nuevas y no escriben en la entrada, ni siquiera para `[]` o `[1]`. Los tests pasan siempre una copia (`list(...)`) del fixture compartido y comprueban la identidad con `is`/`is not`.
- **Ausencia:** `None` representa la entrada ausente y se devuelve tal cual; `[]` es una salida vacía válida. No se lanza ninguna excepción de validación ni se usan códigos numéricos o booleanos de éxito.
- **Recursión e iteración:** sin *TCO* en Python, la versión de quick **itera** la partición mayor y recursa la menor, por lo que la pila es $O(\log n)$. Merge recursa $\lceil \log_2 n \rceil$ niveles y el LLRB recursa la altura del árbol; `_sift_down` y `_heap_build` son iterativos. No hay versiones con acumulador porque el contrato no las pide.
- **Heap plano:** el árbol se representa implícitamente en la lista (hijos `2i+1`/`2i+2`), sin nodos enlazados, con construcción bottom-up $O(n)$ y sin memoria auxiliar más allá de índices.
- **Nodo propio:** `_Node` guarda `key`, `count`, `color`, `left` y `right`; ninguna estructura se importa de una biblioteca. El color es un `Literal["red", "black"]` con las constantes `_RED`/`_BLACK` y `_opposite` centraliza el cambio. Las rotaciones transfieren el color del enlace y la raíz se pinta de negro tras cada inserción.
- **Contadores y multiplicidad:** insertar una clave repetida solo incrementa `count`; la emisión in-order repite la clave `count` veces, así que el número de nodos es $O(d)$ y la salida $\Theta(n)$.
- **Superficie de prueba (Vía A):** la suite importa `_heap_build`, `_sift_down`, `_llrb_insert`, `_append_in_order` y `_Node` para verificar invariantes de estructura, color y contadores, no solo el orden de los enteros. Esos helpers no se exportan en `__init__.py` ni forman una API pública; se llaman con las precondiciones documentadas (`0 <= root < n <= len(arr)`, raíz posiblemente roja en `_llrb_insert`).
- **Aserciones internas:** `_rotate_left`, `_rotate_right` y `_flip_colors` usan `assert` para documentar precondiciones que el algoritmo garantiza (hijo presente). Ninguna decisión funcional depende de ellas; con `python -O` se eliminan sin cambiar el resultado.
- **Enteros:** Python usa precisión arbitraria, así que no hay desbordamiento en comparaciones ni índices; no se traducen índices a aritmética sin signo.
- **Memoria:** el recolector de Python (conteo de referencias y ciclo) libera listas temporales y nodos del árbol cuando la función retorna; los nodos no tienen puntero al padre, de modo que no se forman ciclos.
- **Organización de la suite:** un único archivo con seis grupos parametrizados; `conftest.py` purga `efficient_sort` de `sys.modules` para que no se reutilice una copia previa. Cada ejecución usa entradas aisladas y `Counter` para frecuencias.

**EN:**

- **Mutability and ownership:** Python lists are mutable. `quick_sort` and `heap_sort` swap elements in the received list and return **that same reference**; `merge_sort` and `red_black_tree_sort` build new lists and never write to the input, not even for `[]` or `[1]`. Tests always pass a copy (`list(...)`) of the shared fixture and check identity with `is`/`is not`.
- **Absence:** `None` represents absent input and is returned unchanged; `[]` is a valid empty output. No validation exception is raised and no numeric or boolean success code is used.
- **Recursion and iteration:** Python has no *TCO*, so the quick version **iterates** the larger partition and recurses the smaller one, keeping the stack at $O(\log n)$. Merge recurses $\lceil \log_2 n \rceil$ levels and the LLRB recurses the tree height; `_sift_down` and `_heap_build` are iterative. There are no accumulator versions because the contract does not ask for them.
- **Flat heap:** the tree is stored implicitly in the list (children `2i+1`/`2i+2`), with no linked nodes, an $O(n)$ bottom-up build, and no auxiliary memory beyond indices.
- **Custom node:** `_Node` holds `key`, `count`, `color`, `left`, and `right`; no structure is imported from a library. Colour is a `Literal["red", "black"]` with the `_RED`/`_BLACK` constants, and `_opposite` centralises the switch. Rotations transfer the link's colour and the root is blackened after every insertion.
- **Counts and multiplicity:** inserting a repeated key only increments `count`; in-order emission repeats the key `count` times, so the node count is $O(d)$ and the output $\Theta(n)$.
- **Test surface (Path A):** the suite imports `_heap_build`, `_sift_down`, `_llrb_insert`, `_append_in_order`, and `_Node` to verify structure, colour, and count invariants, not just integer order. Those helpers are not exported in `__init__.py` and form no public API; they are called under documented preconditions (`0 <= root < n <= len(arr)`, possibly red root in `_llrb_insert`).
- **Internal assertions:** `_rotate_left`, `_rotate_right`, and `_flip_colors` use `assert` to document preconditions the algorithm guarantees (child present). No functional decision depends on them; `python -O` strips them without changing the result.
- **Integers:** Python uses arbitrary precision, so comparisons and indices do not overflow; conceptual indices are never translated into unsigned arithmetic.
- **Memory:** Python's collector (reference counting plus cycle GC) releases temporary lists and tree nodes when the function returns; nodes have no parent pointer, so no cycles form.
- **Suite organisation:** a single file with six parametrized groups; `conftest.py` purges `efficient_sort` from `sys.modules` so no stale copy is reused. Every run uses isolated inputs and `Counter` for frequencies.

**ES:** Este proyecto también está implementado en otros lenguajes. Explora el repositorio principal para consultar las demás versiones.

**EN:** This project is also implemented in other languages. Explore the main repository to see the other versions.

---

## 🔍 Checklist de validación / Validation checklist

- [x] La suite nativa se ejecutó y su salida real está copiada en este README. / The native suite ran and its real output is copied in this README.
- [x] _Algoritmos y operaciones_ incluye explicación teórica (idea, invariantes, terminación, coste) y ejemplo razonado por algoritmo. / _Algorithms & Operations_ includes theoretical explanation (idea, invariants, termination, cost) and a worked example per algorithm.
- [x] Cada caso de la especificación tiene su fila en _Cobertura de pruebas_. / Every specification case has its row in _Test coverage_.
- [x] Cada desviación del pseudocódigo, de la representación de `absent` o de la ubicación esperada está en _Adaptaciones idiomáticas_. / Every deviation from pseudocode, `absent` representation, or expected location is in _Idiomatic adaptations_.
- [x] Cada operación con fallo posible y su coste real/mutabilidad están en _Indicadores de fallo_ y _Algoritmos y operaciones_. / Every fallible operation and its actual cost/mutability are in _Failure indicators_ and _Algorithms & Operations_.
- [x] No hay rutas absolutas del autor, credenciales ni salidas inventadas. / No author absolute paths, credentials, or invented outputs.
- [x] Los enlaces relativos resuelven dentro del repositorio y el documento es bilingüe. / Relative links resolve inside the repository and the document is bilingual.
- [x] Ninguna sección copia en bloque lo que ya dice la especificación. / No section copies the specification verbatim.

---

## 📚 Referencias / References

| Tipo / Kind | Referencia / Reference |
|---|---|
| Especificación / Specification | [`08_Efficient_Sort.md`](../../../../docs/core/algorithms/08_Efficient_Sort.md) |
| Guía por familias / Family guide | [`08_Efficient_Sort.md`](../../../../docs/implementations/08_Efficient_Sort.md) |
| Primera base del lenguaje / First language reference | [`data_structures_basics`](../data_structures_basics/) |
| Segunda base del lenguaje / Second language reference | [`numbers`](../../foundations/numbers/) |
| Acta de evidencia del sprint / Sprint evidence record | [`docs/evidence/algorithms/efficient_sort/python.md`](../../../../docs/evidence/algorithms/efficient_sort/python.md) |
| Guía de inicialización / Initialisation guide | [`core/00_Project_Initialization_Guide.md`](../../../../docs/core/00_Project_Initialization_Guide.md) |
| Adaptaciones idiomáticas / Idiomatic adaptations | [`AGENT_Template.md`](../../../../docs/AGENT_Template.md) |
| Validación de la documentación / Documentation validation | [`WORKFLOW.md`](../../../../docs/WORKFLOW.md) |
| Documentación oficial del lenguaje / Language official docs | [Python — Sorting HOW TO](https://docs.python.org/3/howto/sorting.html) |

---

*[← Volver a Algoritmos / Back to Algorithms](../README.md) | [↑ Volver a inicio / Back to home](../../../README.md)*
