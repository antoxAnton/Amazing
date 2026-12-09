"""Create all necessary outputs for the output file."""


def check_walls(grid: list[list[int]], x: int, y: int) -> str:
    """Create a hexadecimal representation of a cell based on its walls."""
    value = 0
    if grid[y - 1][x] == 1:
        value = value | 1
    if grid[y][x + 1] == 1:
        value = value | 2
    if grid[y + 1][x] == 1:
        value = value | 4
    if grid[y][x - 1] == 1:
        value = value | 8
    result = format(value, 'x')
    return (result)


def maze_to_hex(grid: list[list[int]]) -> list[str]:
    """Create a hexadecimal representation of each cell in a maze."""
    width = len(grid[0])
    height = len(grid)
    result: list[str] = []
    x = 1
    y = 1
    while y < height:
        line: str = ""
        x = 1
        while x < width:
            hexa = check_walls(grid, x, y)
            line = line + hexa
            x += 2
        result.append(line)
        y += 2
    return (result)


def short_way(grid: list[list[int]], start_point: tuple[int, int]) -> str:
    """Create the shortest-path string with directions for each step."""
    letters = {(-2, 0): "N", (2, 0): "S", (0, 2): "E", (0, -2): "W"}
    result = ""
    current_x, current_y = start_point
    current_y = current_y*2 + 1
    current_x = current_x*2 + 1
    visited: set[tuple[int, int]] = {(current_y, current_x)}

    while grid[current_y][current_x] not in (9, 99):
        for (dy, dx), letter in letters.items():
            wall_y = current_y + dy // 2
            wall_x = current_x + dx // 2
            next_y = current_y + dy
            next_x = current_x + dx
            if (
                grid[wall_y][wall_x] == 8
                and (next_y, next_x) not in visited
                and grid[next_y][next_x] in (8, 9, 99)
            ):
                visited.add((next_y, next_x))
                current_y, current_x = next_y, next_x
                result += letter
                break
    return result


def make_file(
        grid: list[list[int]], start_point: tuple[int, int],
        exit_point: tuple[int, int]
        ) -> list[str]:
    """Create the final required output before writing it to a file."""
    result = maze_to_hex(grid)
    result.append(f"\n{start_point[0]},{start_point[1]}")
    result.append(f"{exit_point[0]},{exit_point[1]}")
    result.append(short_way(grid, start_point))
    return (result)
