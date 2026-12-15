# Algorithms Pure — Python

Implementaciones de la [Fase 1 — Algoritmos Puros](https://yorche3.github.io/programming_languages/ROADMAP/#fase-1--algoritmos-puros--algorithms-pure-) en **Python**: ordenamientos elementales, estructuras de datos propias, ordenamientos óptimos y distribuidos, y búsqueda.

Los módulos de esta fase trabajan sobre **listas mutables**: unos ordenan **in-place** y devuelven la misma referencia y otros devuelven una lista nueva, y ninguno necesita un tipo opcional para el indicador de fallo: una entrada `None` devuelve `None`.

---

## 📂 Módulos / Modules

| Módulo | Especificación | Enfoque | Tests | Estado |
|--------|---------------|---------|:-----:|:------:|
| [`naive_sort/`](naive_sort/) | [05_Naive_Sort](https://yorche3.github.io/programming_languages/core/algorithms/05_Naive_Sort/) | `pytest` | 3 | ✅ |
| [`data_structures_basics/`](data_structures_basics/) | [06_Data_Structures_Basics](https://yorche3.github.io/programming_languages/core/algorithms/06_Data_Structures_Basics/) | `pytest` | 4 | ✅ |
| [`data_structures_advanced/`](data_structures_advanced/) | [07_Data_Structures_Advanced](https://yorche3.github.io/programming_languages/core/algorithms/07_Data_Structures_Advanced/) | `pytest` | 23 | ✅ |
| [`efficient_sort/`](efficient_sort/) | [08_Efficient_Sort](https://yorche3.github.io/programming_languages/core/algorithms/08_Efficient_Sort/) | `pytest` | 6 | ✅ |

---

## 📁 Estructura / Structure

```text
algorithms/
├── naive_sort/                      # 05_Naive_Sort
│   ├── pyproject.toml               # Librería (PEP 621) + configuración de pytest
│   ├── conftest.py                  # sys.path para tests
│   ├── .gitignore                   # Ignora artefactos
│   ├── src/
│   │   └── naive_sort.py            # 3 funciones del contrato
│   ├── tests/
│   │   └── naive_sort_tests.py      # 3 tests × 8 casos
│   └── README.md
├── data_structures_basics/          # 06_Data_Structures_Basics
│   ├── pyproject.toml               # Librería (PEP 621) + configuración de pytest
│   ├── conftest.py                  # sys.path para tests
│   ├── src/
│   │   └── data_structures_basics/
│   │       ├── __init__.py          # Exporta Node, LinkedList, Stack, Queue
│   │       ├── node.py              # Celda enlazada compartida
│   │       ├── linked_list.py       # Lista simplemente enlazada
│   │       ├── stack.py             # Pila LIFO independiente
│   │       ├── queue.py             # Cola FIFO independiente
│   │       └── py.typed             # Marcador PEP 561
│   ├── tests/
│   │   └── data_structures_basics_tests.py # 4 tests (Node, LinkedList, Stack, Queue)
│   └── README.md
├── data_structures_advanced/        # 07_Data_Structures_Advanced
    ├── pyproject.toml               # Librería (PEP 621) + configuración de pytest
    ├── conftest.py                  # sys.path para tests
    ├── .gitignore                   # Ignora artefactos
    ├── src/
    │   └── data_structures_advanced/
    │       ├── __init__.py          # Exporta Node, TreeNode, BinaryTree, Graph
    │       ├── node.py              # Clase base Node con valor
    │       ├── tree_node.py         # Nodo de árbol con left y right
    │       ├── graph_node.py        # Nodo de grafo con adyacencia y registro
    │       ├── binary_tree.py       # Árbol binario de búsqueda (BST)
    │       ├── graph.py             # Grafo dirigido con registro enlazado
    │       └── py.typed             # Marcador PEP 561
    ├── tests/
    │   └── data_structures_advanced_tests.py # 23 tests (TreeNode, BinaryTree, Graph)
    └── README.md
└── efficient_sort/                  # 08_Efficient_Sort
    ├── pyproject.toml               # Librería (PEP 621) + configuración de pytest
    ├── conftest.py                  # sys.path para tests
    ├── .python-version              # Fija 3.12
    ├── .gitignore                   # Ignora artefactos
    ├── src/
    │   └── efficient_sort/
    │       ├── __init__.py          # Exporta quick_sort, merge_sort, heap_sort, red_black_tree_sort
    │       ├── efficient_sort.py    # Las 4 funciones y los helpers internos
    │       └── py.typed             # Marcador PEP 561
    ├── tests/
    │   └── efficient_sort_tests.py  # 6 grupos parametrizados (93 ejecuciones)
    ├── uv.lock                      # Lockfile del grupo de desarrollo
    └── README.md
```

---

## 🛠️ Patrón común / Common Pattern

| Característica | Descripción |
|---------------|-------------|
| **Runtime** | CPython 3.8+ (intérprete, sin paso de compilación a un artefacto) |
| **CLI** | `pytest` |
| **Andamiaje** | ✍️ Estructura manual (`mkdir -p src tests` + `pyproject.toml` + `conftest.py`), la que ya usa [`foundations/numbers/`](../foundations/numbers/); la guía también marca 🔧 `uv init --lib`, que no está instalado en este entorno |
| **Framework de tests** | pytest, configurado en `pyproject.toml` (`testpaths = ["tests"]`, `python_files = ["*_tests.py"]`) |
| **Runner** | El propio pytest: descubre las funciones `test_*`; no hay archivo `run_tests` |
| **Separación** | `src/` (módulo) ↔ `tests/` (suites) |
| **Import** | `conftest.py` añade `src/` a `sys.path`, así no hace falta instalar la librería |
| **Nombre del paquete** | Sufijo `-algorithms` (`naive-sort-algorithms`), como `numbers-algorithms` |
| **Iteración** | Bucles `for` sobre `range` y `while` con índices; Python no tiene recursión de cola garantizada |
| **Indexación** | Directa (`arr[i]`) y sin estructuras auxiliares; las cotas las decide el algoritmo |
| **API** | Una función por algoritmo, con `arr` como nombre del parámetro (el de la documentación) |
| **Mutabilidad** | Las listas son mutables → los algoritmos ordenan *in-place* y devuelven la misma lista; los tests pasan una copia por caso |
| **Variantes** | `quick_sort` y `heap_sort` ordenan *in-place* (devuelven la misma referencia); `merge_sort` y `red_black_tree_sort` devuelven una lista nueva y conservan la entrada intacta |
| **Naming** | `snake_case` idéntico al de la especificación (`selection_sort`), con el nombre como nombre del test |
| **Nulabilidad** | `None` es representable: el caso nulo se incluye y devuelve `None` sin lanzar excepciones |
| **Verificación estática** | `python3 -W error -m py_compile …`; el entorno del repositorio no tiene linters (`ruff`, `flake8`, `pylint`, `mypy`) |
| **Artefactos** | `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `*.egg-info/`, `build/`, `dist/` — ignorados por el `.gitignore` del módulo |

---

## 🚀 Compilación rápida / Quick Build

```bash
# Naive Sort Tests
cd naive_sort
pytest

# Data Structures Basics Tests
cd ../data_structures_basics
pytest

# Data Structures Advanced Tests
cd ../data_structures_advanced
pytest

# Efficient Sort Tests
cd ../efficient_sort
pytest
```

---

## ▶️ Siguiente / Next

👉 Continúa con los módulos pendientes de esta fase en el [Roadmap](https://yorche3.github.io/programming_languages/ROADMAP/).
👉 Continue with the pending modules of this phase in the [Roadmap](https://yorche3.github.io/programming_languages/ROADMAP/).

---

*[← Volver a Core](../README.md)*

*🌐 [github.com/yorche3/programming_languages](https://github.com/yorche3/programming_languages) · [GitHub Pages](https://yorche3.github.io/programming_languages/)*
