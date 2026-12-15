"""Two Algorithms, Three Generators, One Validator, And short way searcher.

Two algorithms for creating maze. Backtracking Algorithm 'BTA' and Kruskal
algorithm. Both create 'Perfect Maze' - no loops. Pack-man style maze
is created based on the 'BTA' model.
"""

import random
from collections import deque
from typing import Any, Iterator


def test_placing_logo(grid: list[list[int]]) -> list[int]:
    """Try to put logo, to see if there are any Entrance/Exit points.

    It will move logo one step to the right and/or one step down
    until there is free space for a logo or
    until there is no space on the grid.
    """
    shifting = [0, 0]
    flag = True
    while flag:
        flag = False
        height = len(grid) if len(grid) % 2 == 0 else (len(grid) - 1)
        width = len(grid[0]) if len(grid[0]) % 2 == 0 else (len(grid[0]) - 1)

        width_center = width // 2 if (width // 2) % 2 != 0 else (
            width // 2 + 1)
        height_center = height // 2 if (height // 2) % 2 != 0 else (
            height // 2 + 1)
        width_center += shifting[0]
        height_center += shifting[1]
        center = (width_center, height_center)
        if center[0] + 9 > len(grid[0]) or center[1] + 7 > len(grid):
            return shifting     # in case logo moved outside borders of Maze
        if grid[center[1]][center[0] - 4] in (3, 9):
            flag = True
            shifting[1] += 2

        for i in range(center[1] - 4, center[1] + 2, 2):
            if (
                grid[i][center[0] - 6] in (3, 9)
                or grid[i + 4][center[0] - 2] in (3, 9)
            ):
                flag = True
                shifting[0] += 2

        if (
            grid[center[1]-2][center[0] + 6] in (3, 9)
            or grid[center[1]+2][center[0] + 2] in (3, 9)
        ):
            flag = True
            shifting[0] += 2

        for i in range(center[0] + 2, center[0] + 8, 2):
            if (
                grid[center[1]-4][i] in (3, 9)
                or grid[center[1]][i] in (3, 9)
                or grid[center[1]+4][i] in (3, 9)
            ):
                flag = True
                shifting[1] += 2

    return shifting


def build_logo(grid: list[list[int]]) -> Any:
    """Create a logo '42'."""
    test = test_placing_logo(grid)
    height = len(grid) if len(grid) % 2 == 0 else (len(grid) - 1)
    width = len(grid[0]) if len(grid[0]) % 2 == 0 else (len(grid[0]) - 1)

    width_center = width // 2 if (width // 2) % 2 != 0 else (width // 2 + 1)
    height_center = height // 2 if (height // 2) % 2 != 0 else (
        height // 2 + 1)
    center = [width_center, height_center]
    center[0] += test[0]
    center[1] += test[1]
    if center[0] + 9 > len(grid[0]) or center[1] + 7 > len(grid):
        return ("Logo outside borders, beacause of Entry/Exit point", grid)
    grid[center[1]][center[0] - 4] = 42
    for i in range(center[1] - 4, center[1] + 2, 2):
        grid[i][center[0] - 6] = 42
        grid[i + 4][center[0] - 2] = 42

    grid[center[1]-2][center[0] + 6] = 42
    grid[center[1]+2][center[0] + 2] = 42
    for i in range(center[0] + 2, center[0] + 8, 2):
        grid[center[1]-4][i] = 42
        grid[center[1]][i] = 42
        grid[center[1]+4][i] = 42
    return None, grid


def grid_generator(width: int, height: int, start: list[int],
                   exit: list[int]) -> Any:
    """Create a grid with the required parameters.

    A wall is not counted as a cell when presented visually
    or when maze parameters are saved to a file.
    To build a maze and represent each wall as '1', we need 'size' * 2 + 1
    cells (each corridor is a cell with adjacent walls plus outer borders).
    """

    message: str | None = None
    width = width * 2 + 1
    height = height * 2 + 1
    grid = [[1] * width for _ in range(height)]
    grid = set_start_end(grid, start, exit)
    if width > 9 * 2 + 1 and height > 7 * 2 + 1:
        message, grid = build_logo(grid)
    else:
        message = (
            "The size of maze is small, for printing logo."
            "Generating, without Logo...")
    return (grid, message)


def set_start_end(grid: list[list[int]], start: list[int],
                  exit: list[int]) -> list[list[int]]:
    """Mark Entry and Exit point on Maze board, by 3 - Entry, 9 - Exit."""

    y, x = start
    grid[y][x] = 3
    y, x = exit
    grid[y][x] = 9
    return grid


def build_perfect_maze_steps(
        grid: list[list[int]], seed: str | None = None
        ) -> Iterator[list[list[int]]]:
    """Build a 'BTA' maze without closed loops and with dead-ends.

    Step-by-step generator using yield; must be called with next() or a loop.
    Start from the initial point and proceed in a random direction from all
    available options. If no directions are available, backtrack one step
    and try the remaining directions from there.
    """

    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    start = [1, 1]
    grid[1][1] = 0
    stack = [tuple(start)]
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    while stack:
        current_y, current_x = stack[-1]
        available_neighbors = []
        for y, x in directions:
            checked_x = x + current_x
            checked_y = y + current_y
            if (
                len(grid) > checked_y > 0
                and len(grid[0]) > checked_x > 0
                and (grid[checked_y][checked_x] in (1, 9, 3))
            ):
                available_neighbors.append((checked_y, checked_x,
                                            y // 2, x // 2))
        if available_neighbors:
            new_y, new_x, wall_y, wall_x = rng.choice(available_neighbors)
            grid[new_y][new_x] = 0
            stack.append((new_y, new_x))
            grid[current_y + wall_y][current_x + wall_x] = 0
            yield grid
        else:
            stack.pop()


def build_perfect_maze(
        grid: list[list[int]], seed: str | None = None) -> list[list[int]]:
    """Generate a complete perfect maze immediately without rendering."""

    for _ in build_perfect_maze_steps(grid, seed):
        pass
    return grid


def build_packman_style_steps(
        grid: list[list[int]], seed: str | None = None
        ) -> Iterator[list[list[int]]]:
    """Build a maze without dead-ends using a modified backtracker algorithm.

    Follow the standard 'BTA' path until there are no possibilities
    for the next step, then break a random wall to connect the dead-end
    into a corridor.
    """

    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    start = [1, 1]
    grid[1][1] = 0
    stack = [tuple(start)]                             # --> start point
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    while stack:
        current_y, current_x = stack[-1]
        available_neighbors = []
        for y, x in directions:
            checked_x = x + current_x
            checked_y = y + current_y
            if (
                len(grid) > checked_y > 0
                and len(grid[0]) > checked_x > 0
                and (grid[checked_y][checked_x] in (1, 3, 9))
            ):
                available_neighbors.append((checked_y, checked_x,
                                            y // 2, x // 2))
        if available_neighbors:
            new_y, new_x, wall_y, wall_x = rng.choice(available_neighbors)
            grid[new_y][new_x] = 0
            stack.append((new_y, new_x))
            grid[current_y + wall_y][current_x + wall_x] = 0
        else:
            new_directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
            closed_walls = []
            behind_wall = []
            for y, x in new_directions:
                checked_x = x + current_x
                checked_y = y + current_y
                behind_wall_x = x * 2 + current_x
                behind_wall_y = y * 2 + current_y
                if grid[checked_y][checked_x] in (1, 42):
                    closed_walls.append((checked_y, checked_x))
                    if (
                        len(grid) - 1 > behind_wall_y > 0
                        and len(grid[0]) - 1 > behind_wall_x > 0
                        and (grid[behind_wall_y][behind_wall_x] != 42)
                    ):
                        behind_wall.append((checked_y, checked_x))
            if len(closed_walls) == 3 and len(behind_wall) > 0:
                new_y, new_x = rng.choice(behind_wall)
                grid[new_y][new_x] = 0

            # To test 'validation function uncomment here,
            # and comment 'if' before
            # if len(closed_walls) == 2 and len(behind_wall) > 0:
            #     for new_y, new_x in (behind_wall):
            #         grid[new_y][new_x] = 0
            stack.pop()
        yield grid


def build_packman_style(
        grid: list[list[int]], seed: str | None = None) -> list[list[int]]:
    """Generate a complete Pac-Man-style maze immediately without rendering."""
    for _ in build_packman_style_steps(grid, seed):
        pass
    return grid


def break_the_walls(
        grid: list[list[int]], rng: random.Random, walls: set[tuple[int, int]]
        ) -> Iterator[list[list[int]]]:
    """Break walls to merge separate regions of the maze.

    Helper function for Kruskal's algorithm.
    """
    wall_list = sorted(walls)   # 1. Convert set -> sorted list
    rng.shuffle(wall_list)
    for wall_y, wall_x in wall_list:
        if wall_y % 2 == 0:
            if grid[wall_y - 1][wall_x] == grid[wall_y + 1][wall_x]:
                continue
            else:
                grid[wall_y][wall_x] = 0
                minimum = min(
                    grid[wall_y - 1][wall_x], grid[wall_y + 1][wall_x])
                need_to_change = max(
                    grid[wall_y - 1][wall_x], grid[wall_y + 1][wall_x])
        else:
            if grid[wall_y][wall_x - 1] == grid[wall_y][wall_x + 1]:
                continue
            else:
                grid[wall_y][wall_x] = 0
                minimum = min(
                    grid[wall_y][wall_x - 1], grid[wall_y][wall_x + 1])
                need_to_change = max(
                    grid[wall_y][wall_x - 1], grid[wall_y][wall_x + 1])
        for cy in range(1, len(grid) - 1, 2):
            for cx in range(1, len(grid[0]) - 1, 2):
                if grid[cy][cx] == need_to_change:
                    grid[cy][cx] = minimum
        yield grid


def kruskal_algorithm_steps(
        grid: list[list[int]], seed: str | None = None
        ) -> Iterator[list[list[int]]]:
    """Generate a 'Perfect' maze using Kruskal's algorithm.

    Start with each corridor cell as an isolated room with its own ID.
    Randomly destroy walls between rooms and merge their IDs.
    If a wall separates two cells that already share the same ID, leave it
    intact to avoid creating loops.
    """
    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    walls: set[tuple[int, int]] = set()
    index = 101
    for y in range(1, len(grid) - 1, 2):
        x = 1
        for x in range(1, len(grid[0]) - 1, 2):
            if grid[y][x] == 42:
                continue
            if grid[y][x] != 42:
                if index == 42:
                    index += 1
                grid[y][x] = index
                index += 1
            if x + 2 < len(grid[0]) - 1 and grid[y][x+2] != 42:
                walls.add((y, x + 1))
            if y + 2 < len(grid) - 1 and grid[y + 2][x] != 42:
                walls.add((y+1, x))
    yield from break_the_walls(grid, rng, walls)
    for cy in range(1, len(grid) - 1, 2):
        for cx in range(1, len(grid[0]) - 1, 2):
            if grid[cy][cx] not in (1, 42):
                grid[cy][cx] = 0


def kruskal_algorithm(
        grid: list[list[int]], seed: str | None = None) -> list[list[int]]:
    """Generate a complete Kruskal maze immediately without rendering."""
    for _ in kruskal_algorithm_steps(grid, seed):
        pass
    return grid


def prim_algorithm_steps(
        grid: list[list[int]], seed: str | None = None
        ) -> Iterator[list[list[int]]]:
    """Generate perfect maze with randomized Prim algorithm using yield"""
    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    y = rng.randrange(1, len(grid), 2)
    x = rng.randrange(1, len(grid[0]), 2)

    while grid[y][x] == 42:
        y = rng.randrange(1, len(grid), 2)
        x = rng.randrange(1, len(grid[0]), 2)
    grid[y][x] = 0
    frontier = []
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    for changey, changex in directions:
        newy = y + changey
        newx = x + changex
        if newy > 0 and newy < len(grid) - 1:
            if newx > 0 and newx < len(grid[0]) - 1:
                if grid[newy][newx] in (1, 3, 9):
                    frontier.append((y, x, newy, newx))

    while frontier:
        index = rng.randrange(len(frontier))
        y, x, newy, newx = frontier.pop(index)
        if grid[newy][newx] in (1, 3, 9):
            wall_x = (newx + x) // 2
            wall_y = (newy + y) // 2
            grid[wall_y][wall_x] = 0
            grid[newy][newx] = 0
        for changey, changex in directions:
            ny = newy + changey
            nx = newx + changex
            if ny > 0 and ny < len(grid) - 1:
                if nx > 0 and nx < len(grid[0]) - 1:
                    if grid[ny][nx] in (1, 3, 9):
                        frontier.append((newy, newx, ny, nx))
        yield grid


def prim_algorithm(
        grid: list[list[int]], seed: str | None = None) -> list[list[int]]:
    """Generate a complete Prin maze immediately without rendering."""
    for _ in prim_algorithm_steps(grid, seed):
        pass
    return grid


def run_short_way(
        grid: list[list[int]], stack: list[tuple[int, int]]
        ) -> list[list[int]]:
    """Mark the shortest path from Entry to Exit on the maze grid with '8'."""
    for i in range(1, len(stack)):
        y, x = stack[i]
        if grid[y][x] not in (9, 99):
            grid[y][x] = 8
        one_before_y, one_before_x = stack[i-1]
        direction_x = x - one_before_x
        direction_y = y - one_before_y
        x += 1 if direction_x < 0 else (-1 if direction_x > 0 else 0)
        y += 1 if direction_y < 0 else (-1 if direction_y > 0 else 0)

        grid[y][x] = 8
    return grid


def find_short_way(grid: list[list[int]], start: list[int]) -> Any:
    """Find the shortest path from Entry to Exit using BFS."""
    start_pos = (start[0], start[1])
    queue: deque[tuple[int, int]] = deque([start_pos])
    visited: set[tuple[int, int]] = {start_pos}
    parent: dict[tuple[int, int], tuple[int, int]] = {}
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    exit_pos: tuple[int, int] | None = None

    while queue:
        current_y, current_x = queue.popleft()

        # First time reaching the exit is guaranteed to be the shortest path
        if grid[current_y][current_x] in (9, 99):
            exit_pos = (current_y, current_x)
            break

        for dy, dx in directions:
            wall_y = current_y + dy // 2
            wall_x = current_x + dx // 2
            next_y = current_y + dy
            next_x = current_x + dx

            if (
                0 < next_y < len(grid) - 1
                and 0 < next_x < len(grid[0]) - 1
                and (next_y, next_x) not in visited
                and grid[wall_y][wall_x] == 0
                and grid[next_y][next_x] in (0, 9, 99)
            ):
                visited.add((next_y, next_x))
                parent[(next_y, next_x)] = (current_y, current_x)
                queue.append((next_y, next_x))
    message: str | None = None
    if exit_pos is None:
        message = "No 'Way' found"
        return (grid, message)

    # Reconstruct the shortest path from exit back to start
    shortest_stack: list[tuple[int, int]] = []
    curr: tuple[int, int] | None = exit_pos
    while curr is not None:
        shortest_stack.append(curr)
        curr = parent.get(curr)
    shortest_stack.reverse()
    grid = run_short_way(grid, shortest_stack)
    return (grid, message)


def validate_maze(grid: list[list[int]]) -> str:
    """Validate that the maze contains no open 3 x 3 rooms."""
    for cy in range(1, len(grid) - 4, 2):
        for cx in range(1, len(grid[0]) - 4, 2):
            if (
                grid[cy][cx + 1] != 1
                and grid[cy][cx + 3] != 1
                # Row 1 (cy + 1)
                and grid[cy + 1][cx] != 1
                and grid[cy + 1][cx + 2] != 1
                and grid[cy + 1][cx + 4] != 1
                # Row 2 (cy + 2)
                and grid[cy + 2][cx + 1] != 1
                and grid[cy + 2][cx + 3] != 1
                # Row 3 (cy + 3)
                and grid[cy + 3][cx] != 1
                and grid[cy + 3][cx + 2] != 1
                and grid[cy + 3][cx + 4] != 1
                # Row 4 (cy + 4)
                and grid[cy + 4][cx + 1] != 1
                and grid[cy + 4][cx + 3] != 1
            ):
                return "Invalid!!"
    return "Valid"


class MazeGenerator:
    """Reusable maze generator and shortest-path solver."""

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int] = (0, 0),
        exit: tuple[int, int] = (0, 0),
        algorithm: str | None = "BTA",
        seed: str | None = None,
        perfect: bool = True,
    ) -> None:
        if width <= 1 or height <= 1:
            raise ValueError("Size of maze must be bigger than 1 x 1")
        if entry[0] < 0 or entry[1] < 0:
            raise ValueError("Entry coordinates must be positive or 0")
        if exit[0] < 0 or exit[1] < 0:
            raise ValueError("Exit coordinates must be positive or 0")
        if entry[0] >= width or entry[1] >= height:
            raise ValueError("Entry coordinates outside Maze borders")
        if exit[0] >= width or exit[1] >= height:
            raise ValueError("Exit coordinates outside Maze borders")
        if entry == exit:
            raise ValueError("Entry and Exit coordinates are same")
        if algorithm is not None and (
                algorithm not in ("BTA", "Kruskal", "Prim")):
            raise ValueError(
                "Type of algorithm, if not None, must be 'BTA' or 'Kruskal'")

        self.width = width
        self.height = height
        self.entry = [entry[1] * 2 + 1, entry[0] * 2 + 1]
        self.exit = [exit[1] * 2 + 1, exit[0] * 2 + 1]
        self.seed = seed
        self.perfect = perfect
        self.algorithm = algorithm
        self.grid: list[list[int]] = []
        self.messages: list[str] = []

    def generate_steps(self) -> Iterator[list[list[int]]]:
        """Yield each step of maze generation and shortest-path solving."""

        self.messages = []
        self.grid, message = grid_generator(
            self.width, self.height, self.entry, self.exit
        )
        if message:
            self.messages.append(message)
        self.messages.append("Loading...")
        yield self.grid
        if not self.perfect:
            yield from build_packman_style_steps(self.grid, self.seed)
        elif self.algorithm == "Kruskal":
            yield from kruskal_algorithm_steps(self.grid, self.seed)
        elif self.algorithm == "Prim":
            yield from prim_algorithm_steps(self.grid, self.seed)
        else:
            yield from build_perfect_maze_steps(self.grid, self.seed)
        self.messages.remove("Loading...")
        self.grid = set_start_end(self.grid, self.entry, self.exit)
        self.grid, message = find_short_way(self.grid, self.entry)
        if message:
            self.messages.append(message)
        message = validate_maze(self.grid)
        if message:
            self.messages.append(message)
        yield self.grid

    def generate(self) -> list[list[int]]:
        """Generate the maze immediately and solve the shortest path."""
        for _ in self.generate_steps():
            pass
        return self.grid
