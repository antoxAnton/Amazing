import random
import visual
import parser
import exporter
import time
from typing import Any, Iterator


def print_grid(grid: list[list[int]]) -> None:
    """Debugging function"""

    for x in range(0,len(grid)):
        print(grid[x])


def test_placing_logo(grid: list[list[int]]) -> list[int]:
    """This function will try to put logo, without doing it, to check if it falling on exit/entry coordinats"""

    shifting = [0, 0]
    flag = True
    while flag:
        flag = False
        height = len(grid) if len(grid) % 2 == 0 else (len(grid) - 1)
        width = len(grid[0]) if len(grid[0]) %2 == 0 else (len(grid[0]) - 1)
            
        width_center = width // 2 if (width // 2) % 2 != 0 else (width // 2 + 1)
        height_center = height // 2 if (height // 2) % 2 != 0 else (height // 2 + 1)
        width_center += shifting[0]
        height_center += shifting[1]
        center = (width_center, height_center)
        if center[0] + 9 > len(grid[0]) or center[1] + 7 > len(grid):
            return shifting     # in case logo moved outside borders of Maze
        if grid[center[1]][center[0] - 4] in (3, 9):
            flag = True
            shifting[1] += 2
        
        for i in range(center[1] - 4, center[1] + 2, 2):
            if grid[i][center[0] - 6] in (3, 9) or grid[i + 4][center[0] - 2] in (3, 9):
                flag = True
                shifting[0] += 2

        if grid[center[1]-2][center[0] + 6] in (3, 9) or grid[center[1]+2][center[0] + 2] in (3, 9):
            flag = True
            shifting[0] += 2
        
        for i in range(center[0] + 2, center[0] + 8, 2):
            if grid[center[1]-4][i] in (3, 9) or grid[center[1]][i] in (3, 9) or grid[center[1]+4][i] in (3, 9):
                flag = True
                shifting[1] += 2

    return shifting


def build_logo(grid: list[list[int]]) -> list[list[int]]:
    """Creating logo function"""

    test = test_placing_logo(grid)
    height = len(grid) if len(grid) % 2 == 0 else (len(grid) - 1)
    width = len(grid[0]) if len(grid[0]) %2 == 0 else (len(grid[0]) - 1)
    
    width_center = width // 2 if (width // 2) % 2 != 0 else (width // 2 + 1)
    height_center = height // 2 if (height // 2) % 2 != 0 else (height // 2 + 1)
    center = [width_center, height_center]
    center[0] += test[0]
    center[1] += test[1]
    if center[0] + 9 > len(grid[0]) or center[1] + 7 > len(grid):
        return grid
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

    # print_grid(grid)
    return grid


def grid_generator(width: int, height: int, start: list[int], exit: list[int]) -> Any:
    """Creating grid with parametrs from config.txt, all the board are wallls"""
    
    message: str | None = None
    width = width * 2 + 1
    height = height * 2 + 1
    grid = [[1] * width for _ in range(height)]
    grid = set_start_end(grid, start, exit)
    if width > 9 * 2 + 1 and height > 7 * 2 + 1:
        grid = build_logo(grid)
    else:
        message = ("The size of maze is small, for printing logo. " \
                "Generating, without Logo...")

    # visual.frame_render(grid, first_frame=True)     # visualising first frame

    return (grid, message)


def set_start_end(grid: list[list[int]], start: list[int], exit: list[int]) -> list[list[int]]:
    """Marking Entry and Exit point on Maze board, by 3 - Entry, 9 - Exit"""
    
    y, x = start
    grid[y][x] = 3
    y, x = exit
    grid[y][x] = 9
    return grid


def run_short_way(grid: list[list[int]], stack: list[tuple]) -> list[list[int]]:
    """Running in maze, based on path from Stack(map for short path) and marking each cell with 8 for future visualization"""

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


def build_perfect_maze_steps(
        grid: list[list[int]], start: list[int], seed: str | None = None
        ) -> Iterator[list[list[int]]]:
    """Backtracker algorithm. Building maze without closed loops, with dead-ends"""
    """Step-by-step function, by using yield. Must be called with next() or in 'for' loop"""

    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    stack = [tuple(start)]                             # --> start point
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    while stack:
        # b, a = stack[-1]
        # if grid[b][a] == 99:
        #     grid = run_short_way(grid, stack)
        current_y, current_x = stack[-1]
        available_neighbors = []
        for y, x in directions:
            checked_x = x + current_x
            checked_y = y + current_y
            if len(grid) > checked_y > 0 and len(grid[0]) > checked_x > 0 and (grid[checked_y][checked_x] == 1 or grid[checked_y][checked_x] == 9):
                available_neighbors.append((checked_y, checked_x, y // 2, x // 2))
        if available_neighbors:
            new_y, new_x, wall_y, wall_x = rng.choice(available_neighbors)
            grid[new_y][new_x] = 99 if grid[new_y][new_x] == 9 else 0
            stack.append((new_y, new_x))
            grid[current_y + wall_y][current_x + wall_x] = 0
            yield grid
        else:
            stack.pop()

def build_perfect_maze(
        grid: list[list[int]], start: list[int], seed: str | None = None
        ) -> list[list[int]]:
    """Main, instant, generator of Perfect maze, that runs step-by-step function,
      without rendering it"""
    
    for _ in build_perfect_maze_steps(grid, start, seed):
        pass
    return grid

def build_packman_style_steps(
        grid: list[list[int]], start: list[int], seed: str | None = None
        ) -> Iterator[list[list[int]]]:
        # grid: list[list[int]], start: list[int], delay: float,
        # message: str | None = None, seed: str | None = None
        #) -> list[list[int]]:
    """Backtracker algorithm. Building Maze without dead-ends"""

    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    stack = [tuple(start)]                             # --> start point
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    while stack:
        b, a = stack[-1]
        # if grid[b][a] == 99:
        #     grid = run_short_way(grid, stack)
        current_y, current_x = stack[-1]
        available_neighbors = []
        for y, x in directions:
            checked_x = x + current_x
            checked_y = y + current_y
            if len(grid) > checked_y > 0 and len(grid[0]) > checked_x > 0 and (grid[checked_y][checked_x] == 1 or grid[checked_y][checked_x] == 9):
                available_neighbors.append((checked_y, checked_x, y // 2, x // 2))
        if available_neighbors:
            new_y, new_x, wall_y, wall_x = rng.choice(available_neighbors)
            if grid[new_y][new_x] == 9:
                grid[new_y][new_x] = 99
            else:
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
            stack.pop()
        yield grid
        
        # messages = ["Loading..."]
        # if message:
        #     messages.append(message)
        # visual.frame_render(grid, messages)   # visualising current frame
        # time.sleep(delay)


def build_packman_style(
        grid: list[list[int]], start: list[int], delay: float,
        message: str | None = None, seed: str | None = None
        ) -> list[list[int]]:
    """Main, instant, generator of Packman maze, that runs step-by-step function,
          without rendering it"""
    
    for _ in build_packman_style_steps(grid, start, seed):
        pass

    return grid


def break_the_walls(
        grid: list[list[int]], rng: random.Random, delay: float,
        walls: set[tuple], message: str | None = None
        ) -> list[list[int]]:
    """Breaking walls, to create "common areas" of future Maze"""

    wall_list = sorted(walls)   # 1. Convert set -> deterministic list
    rng.shuffle(wall_list) 
    for wall_y, wall_x in wall_list:
        if wall_y % 2 == 0:
            if grid[wall_y - 1][wall_x] == grid[wall_y + 1][wall_x]:
                continue
            else:
                grid[wall_y][wall_x] = 0
                minimum = min(grid[wall_y - 1][wall_x], grid[wall_y + 1][wall_x])
                need_to_change = max(grid[wall_y - 1][wall_x], grid[wall_y + 1][wall_x])
        else:
            if grid[wall_y][wall_x - 1] == grid[wall_y][wall_x + 1]:
                continue
            else:
                grid[wall_y][wall_x] = 0
                minimum = min(grid[wall_y][wall_x -1], grid[wall_y][wall_x + 1])
                need_to_change = max(grid[wall_y][wall_x - 1], grid[wall_y][wall_x + 1])
        
        for cy in range(1, len(grid) - 1, 2):
            for cx in range(1, len(grid[0]) - 1, 2):
                if grid[cy][cx] == need_to_change:
                    grid[cy][cx] = minimum

        messages = ["Loading..."]
        if message:
            messages.append(message)
        visual.frame_render(grid, messages)
        time.sleep(delay)
    return grid


def kruskal_algorithm(
        grid: list[list[int]], start: list[int], exit: list[int],
        delay: float, message: str | None = None, seed: str | None = None
        ) -> list[list[int]]:
    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    walls: set[tuple] = set()
    index = 101
    for y in range(1, len(grid) - 1, 2):
        x = 1
        for x in range(1, len(grid[0]) - 1, 2):
            if grid[y][x] == 42:
                continue
            if grid[y][x] not in(42, 3, 9, 99):
                if index in (42, 3, 9, 99):
                    index += 1
                grid[y][x] = index
                index += 1
            if x + 2 < len(grid[0]) - 1 and grid [y][x+2] != 42:
                walls.add((y, x + 1))
            if y + 2 < len(grid) - 1 and grid[y + 2][x] != 42:
                walls.add((y+1, x))
#breaking the walls randomally
    grid = break_the_walls(grid, rng, delay, walls, message)
    for cy in range(1, len(grid) - 1, 2):
        for cx in range(1, len(grid[0]) - 1, 2):
            if grid[cy][cx] not in (1, 42):
                grid[cy][cx] = 0
    grid = set_start_end(grid, start, exit)

    return grid


from collections import deque

def find_short_way(grid: list[list[int]], start: list[int]) -> Any:
    """Finds the guaranteed shortest path using BFS (works for both perfect and loop mazes)."""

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

    
def grid_repair(grid: list[list[int]]) -> list[list[int]]:
    """ After manipulations on the grid, bring it again to 1, 0 view """

    for cy in range(1, len(grid) - 1, 2):
        for cx in range(1, len(grid[0]) - 1, 2):
            if grid[cy][cx] not in (1, 3, 9, 99, 42):
                grid[cy][cx] = 0
    return grid


def validate_maze(grid: list[list[int]]) -> str:
    # Stop at len - 5 so cy + 4 and cx + 4 never go out of bounds
    for cy in range(1, len(grid) - 5, 2):
        for cx in range(1, len(grid) - 5, 2):
            if (
                grid[cy][cx] not in (1, 42)
                and grid[cy][cx + 1] not in (1, 42)
                and grid[cy][cx + 2] not in (1, 42)
                and grid[cy][cx + 3] not in (1, 42)
                and grid[cy][cx + 4] not in (1, 42)
                # Row 1 (cy + 1)
                and grid[cy + 1][cx] not in (1, 42)
                and grid[cy + 1][cx + 1] not in (1, 42)
                and grid[cy + 1][cx + 2] not in (1, 42)
                and grid[cy + 1][cx + 3] not in (1, 42)
                and grid[cy + 1][cx + 4] not in (1, 42)
                # Row 2 (cy + 2)
                and grid[cy + 2][cx] not in (1, 42)
                and grid[cy + 2][cx + 1] not in (1, 42)
                and grid[cy + 2][cx + 2] not in (1, 42)
                and grid[cy + 2][cx + 3] not in (1, 42)
                and grid[cy + 2][cx + 4] not in (1, 42)
                # Row 3 (cy + 3)
                and grid[cy + 3][cx] not in (1, 42)
                and grid[cy + 3][cx + 1] not in (1, 42)
                and grid[cy + 3][cx + 2] not in (1, 42)
                and grid[cy + 3][cx + 3] not in (1, 42)
                and grid[cy + 3][cx + 4] not in (1, 42)
                # Row 4 (cy + 4)
                and grid[cy + 4][cx] not in (1, 42)
                and grid[cy + 4][cx + 1] not in (1, 42)
                and grid[cy + 4][cx + 2] not in (1, 42)
                and grid[cy + 4][cx + 3] not in (1, 42)
                and grid[cy + 4][cx + 4] not in (1, 42)
            ):
                return "Invalid"

    return "Valid"


def write_to_file(hexa: list[str], file_name: str) -> None:
    with open(file_name, 'w') as stream:
        for line in hexa:
            stream.write(f"{line}\n")

if __name__ == "__main__":
    while True:
        params = parser.read_file()
        x, y = params.entry
        start_point = [y*2 + 1, x*2 + 1]
        x, y = params.exit
        exit_point = [y*2 + 1, x*2 + 1]
        messages: list[str] = []
        grid, message = grid_generator(params.width, params.height,
                                       start_point, exit_point)
        visual.frame_render(grid, first_frame=True)     # visualising first frame

        messages.append(message)
        if params.algorithm == "Kruskal":
            if params.perfect is True:
                grid = kruskal_algorithm(grid, start_point, exit_point,
                                         params.delay, message, params.seed)
            else:
                grid = build_packman_style(grid, start_point, params.delay,
                                           message, params.seed)
        if params.algorithm == "BTA" or params.algorithm == None:
            if params.perfect is True:
                grid = visual.build_maze(grid, start_point, params.delay, message, params.seed)
                # grid = build_perfect_maze(grid, start_point, params.seed)
            else:
                grid = visual.build_packman(grid, start_point, params.delay,
                                           message, params.seed)
        grid, message = find_short_way(grid, start_point)
        messages.append(message)
        message = validate_maze(grid)
        messages.append(message)
        hexa = exporter.make_file(grid, params.entry, params.exit)
        write_to_file(hexa, params.output_file)
        visual.visual_generator(grid, messages)
