*This project has been created as part of the 42 curriculum by akravche, teder .*

# A-Maze-ing

## Description

**A-Maze-ing** is a configurable maze generator, shortest-path solver, and interactive terminal visualizer (alternative graphical visualization) built in Python as part of the 42 Common Core curriculum.

The goal of the project is to parse and validate user configuration files, generate reproducible perfect or imperfect mazes (incorporating a centered `"42"` block when dimensions allow), compute the shortest path from entry to exit, export the result in a compact hexadecimal wall-bitmask format, and decouple the core generation engine into a standalone, `pip`-installable Python package (`mazegen`).

### Key Features
* **Multiple Generation Algorithms:** Supports Recursive Backtracker (`BTA`), Randomized Kruskal's Algorithm (`Kruskal`), Randomized Prim's Algorithm ('Prim') and a loop-generating Pac-Man-style variant.
* **Guaranteed Shortest Path:** Uses Breadth-First Search (BFS) to find the optimal route and exports step-by-step cardinal directions (`N`, `E`, `S`, `W`).
* **Real-Time Terminal Animation:** Uses Python generators (`yield` / `yield from`) and ANSI escape sequences (`\033`) to animate maze carving frame-by-frame, followed by an interactive menu to regenerate, toggle the shortest path, or change wall colors.
* **Interactive Graphical Visualization:** Uses MiniLibX (`MLX`) to render the maze in a graphical window, with keyboard event hooks to regenerate the maze, toggle the shortest path, and dynamically switch between predefined color palettes.
* **Strict Configuration Validation:** Powered by `Pydantic` to catch missing keys, duplicate entries, invalid types, and out-of-bounds coordinates before execution.

---

## Instructions

### Prerequisites
* Python **3.10+**
* `pip` and `make`

### Installation
*(Optional)* Create and activate a virtual environment first:
```bash
python3 -m venv test_venv
source test_venv/bin/activate
```

Install dependencies and the local `mazegen` package:
```bash
make install
```
<!-- 
To build the distributable `.whl` and `.tar.gz` package files:
```bash
make build
``` -->

### Execution
Run the program using the default `config.txt` file:
```bash
make run
# Or directly:
python3 a_maze_ing.py
# Or
python3 a_maze_ing.py config.txt
```

Run with a custom configuration file:
```bash
python3 a_maze_ing.py custom_config.txt
```

### Linting & Cleanup
Run `flake8` and `mypy` checks:
```bash
make lint
# Or strict type checking:
make lint-strict
```

Clean cache and build artifacts:
```bash
make clean
# Or remove generated .whl files as well:
make fclean
```
### Bonus: Graphical Visualizer (MiniLibX)

An optional graphical visualizer is provided in `visual_mlx.py`. To use it, install the MiniLibX (`MLX`) library manually and adjust `a_maze_ing.py` to invoke the graphical visualizer instead of the default terminal visualizer.

To unpack and install MiniLibX on Ubuntu, run the following command inside your active virtual environment:

```bash
tar -xzf mlx-2.2.tgz
python3 -m pip install ubuntu/mlx-2.2-py3-none-any.whl
```

 Adjust a_maze_ing.py to invoke the graphical visualizer instead of the default terminal visualizer.
| Key | Action |
| :---: | :--- |
| `C` | Cycle through predefined color palettes. |
| `S` | Toggle shortest-path visibility. |
| `R` | Regenerate the maze. |
| `ESC` | Close the graphical window. |
---

## Configuration File Format

The configuration file consists of `KEY=VALUE` pairs (one per line). Blank lines and lines starting with `#` are ignored.

| Key | Type | Required | Description & Constraints |
| :--- | :--- | :---: | :--- |
| `WIDTH` | `int` | Yes | Logical width of the maze (`>= 2`). |
| `HEIGHT` | `int` | Yes | Logical height of the maze (`>= 2`). |
| `ENTRY` | `int,int` | Yes | Starting coordinates `x,y` (must be within bounds). |
| `EXIT` | `int,int` | Yes | Ending coordinates `x,y` (must be within bounds and differ from `ENTRY`). |
| `OUTPUT_FILE` | `str` | Yes | Destination file path for the hexadecimal maze, entry and exit coordinates, and shortest-path output. |
| `PERFECT` | `bool` | Yes | `True` for a perfect maze (no loops); `False` for an imperfect maze. |
| `SEED` | `str` | No | Optional seed string for deterministic, reproducible maze generation. `default: None` |
| `DELAY` | `float` | No | Frame delay in seconds during animation (default: `0.02`, `>= 0`). |
| `ALGORITHM` | `str` | No | Generation algorithm: `"BTA"` (default), `"Kruskal"` or 'Prim'. |

### Example `config.txt`
```ini
# Maze Dimensions
WIDTH=20
HEIGHT=15

# Coordinates (x,y)
ENTRY=0,0
EXIT=19,14

# Output & Generation Settings
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
DELAY=0.02
ALGORITHM=BTA
```
* The very first cell in the maze has coordinates of (0, 0). If the size in config.txt is set to WIDTH=20 and HEIGHT=15, the very last cell will be (19, 14). Setting Entry or Exit points to coordinates (>19, ..) or (.., >14) will raise an error, as those coordinates lie outside the maze grid.

---

## Maze Generation Algorithms & Design Choices

### Algorithms Implemented
1. **Recursive Backtracker (`BTA`):** Carves passages depth-first using an explicit stack, backtracking whenever a cell has no unvisited neighbors.
2. **Randomized Kruskal's Algorithm (`Kruskal`):** Treats every corridor cell as an isolated set with a unique ID, shuffles all internal walls randomly using the seed, and removes walls between distinct sets until a single spanning tree is formed.
3. **Pac-Man Style (`PERFECT=False`):** Extends `BTA` by knocking down one adjacent wall whenever a dead-end (3 closed walls) is encountered during backtracking, eliminating dead-ends while preventing open `3x3` rooms.
4. **Randomized Prim's Algorithm (`Prim`):** Maintains a frontier of possible connections between visited and unvisited cells. Randomly selects connections, removes walls between cells, and expands the frontier until all accessible cells are connected.

### Why These Algorithms Were Chosen
* **Recursive Backtracker (`BTA`)** produces long, winding corridors with natural dead-ends that look visually engaging during step-by-step terminal animation.
* **Kruskal's Algorithm** provides a completely different structural texture (shorter branches and uniform randomness) while serving as a great benchmark for deterministic set-merging.
* **BFS Pathfinding** was chosen over DFS for solving because BFS guarantees the mathematically shortest path even when `PERFECT=False` introduces loops and multiple routes.
* **Randomized Prim's Algorithm** produces shorter corridors and a highly branched maze structure by expanding from multiple previously visited cells. It provides an alternative to the depth-first approach of `BTA` and the set-merging approach of Kruskal's algorithm.

---

## Reusable Code (`mazegen` Package)

The core maze engine is strictly decoupled from all CLI parsing, file I/O, and terminal rendering logic and is packaged inside `mazegen/` (`mazegen-1.0.0-py3-none-any.whl`).

### What Is Reusable & How to Use It
* **`MazeGenerator` class (`from mazegen import MazeGenerator`):** Accepts clean Python arguments (`width`, `height`, `entry`, `exit`, `algorithm` (optional; defaults to Backtracking Algorithm `'BTA'`), `seed` (optional), `perfect`) and exposes:
  * `.generate() -> list[list[int]]`: Builds the complete maze and solves the shortest path immediately (ideal for headless scripts, web backends, or automated tests).
  * `.generate_steps() -> Iterator[list[list[int]]]`: A Python generator yielding the grid state at every carving step, allowing any external UI (terminal, Pygame, MiniLibX, etc.) to animate generation at its own pace.
* **Standalone Functions:** `grid_generator`, `build_perfect_maze`, `kruskal_algorithm`, `build_packman_style`, `find_short_way`, and `validate_maze` can also be imported individually.

* Accessing `maze.messages` provides useful status updates and error messages for developers during maze generation.

### Quick Usage Example
```python
from mazegen import MazeGenerator

maze = MazeGenerator(
    width=15,
    height=10,
    entry=(0, 0),
    exit=(14, 9),
    algorithm="Kruskal",
    seed="42",
    perfect=True,
)
grid = maze.generate()
```

* Returns a list[list[int]]grid of'1's and '0's, where '0'represents an empty cell/corridor and'1'represents a wall. Additionally,'3'marks the Entry point,'9'marks the Exit point,'8'marks the shortest path from Entry to Exit, and'42' marks the logo placement.

---

## Team & Project Management

### Roles
* **`<akravche>`:** Architecture design, `Pydantic` configuration parser (`parser.py`), maze generation algorithms & `mazegen` packaging (`generator.py`), BFS solver, hexadecimal exporter (`exporter.py`), and ANSI terminal visualizer (`visual.py`).
* **`<teder>`:**  Implementation of Randomized Prim's Algorithm, MiniLibX graphical visualizer
                  (visual_mlx.py) -> interactive keyboard controls, dynamic color palettes testing debugging and documentation
### Planning & Evolution
1. **Phase 1 — Core Grid & Algorithms:** Started with a `(2W + 1) x (2H + 1)` integer matrix representation and implemented `BTA` alongside centered `"42"` logo placement with collision shifting.
2. **Phase 2 — Parser, Solver & Exporter:** Added `Pydantic` validation, BFS shortest-path reconstruction, and 4-bit hexadecimal wall encoding (`N=1, E=2, S=4, W=8`).
3. **Phase 3 — Decoupling & Packaging:** Refactored the generation loops using `yield` and `yield from` to strip all UI dependencies out of the engine, added Kruskal's algorithm and `3x3` room validation, and bundled `mazegen` via `pyproject.toml`.
4. **Phase 4 — Extended Algorithms & Graphical Visualization:** Implementation Randomized Prim's Algorithm as an additional maze generation method and developed a graphical visualizer using MiniLibX (MLX), supporting interactive maze regeneration, shortest-path visualization, and dynamic color palettes.
### Reflection
* **What Worked Well:** Using Python generators (`yield` / `yield from`) kept `mazegen` 100% pure and testable while still enabling smooth real-time terminal animations. Using `Pydantic` made configuration error handling clean and reliable.
* **What Could Be Improved:** Adding interactive terminal-resize detection during regeneration and supporting custom ASCII/Unicode box-drawing wall themes in addition to ANSI color blocks.
### Tools Used
* **Python 3.10+**, **Pydantic** (data validation), **setuptools & build** (`.whl` packaging), **flake8 & mypy** (PEP 8 linting and static type checking), **Git**, and **GNU Make**.

---

## Resources

### Classic References
* [Understanding perfect maze generation row after row with Eller algorithm](https://emanueleferonato.com/2021/01/12/understanding-perfect-maze-generation-row-after-row-with-eller-algorithm-using-a-pure-javascript-class/) (Game development, Javascript)
* [Red Blob Games — Introduction to Breadth-First Search (BFS)](https://redblobgames.com)
* [Python Packaging User Guide (`pyproject.toml` & `build`)](https://python.org)
* [Pydantic V2 Documentation — Validators & Models](https://pydantic.dev)
* [ANSI Escape Code Reference](https://wikipedia.org)

### How AI Was Used
AI assistance was used as a learning and code-review aid during development for the following specific tasks:
* **Architecture & Decoupling:** Understanding how to use Python generator functions (`yield` and `yield from`) and `Iterator` type hints to separate step-by-step visualization frames from the core `mazegen` logic.
* **Packaging & Tooling:** Reviewing `pyproject.toml` structure, `src/` package layout, and `Makefile` targets for `build`, `flake8`, and `mypy`.
* **Debugging & Edge Cases:** Identifying subtle issues such as Python `set` hash-seed non-determinism with `SEED`, `ValidationError` vs. `ValueError` exception ordering in `Pydantic`, and `3x3` open-room boundary indexing.
* **Documentation:** Proofreading docstrings for PEP 257 compliance and structuring this `README.md`.

