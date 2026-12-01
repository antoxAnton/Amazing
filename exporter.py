def check_walls(grid: list[list[int]], x: int, y: int) -> str:
    value = 0
    # print(f"position checked {x},{y}")
    if grid[y - 1][x] == 1:
        value = value | 1
    if grid[y][x + 1] == 1:
        value = value | 2
    if grid[y + 1][x] == 1:
        value = value | 4
    if grid[y][x - 1] == 1:
        value = value | 8
    result = format(value, 'x')
    return result


def maze_to_hex(grid: list[list[int]]) -> list[str]:
    width = len(grid[0])
    height = len(grid)
    # width = len(grid)
    # height = len(grid[0])
    result: list[str] = []
    x = 1
    y = 1
    while y < height:
        line: str = ""
        x = 1
        while x < width:
            hexa = check_walls(grid, x ,y)
            line = line + hexa
            x += 2
        result.append(line)
        y += 2
    return result


def make_file(grid: list[list[int]], star_point: tuple[int,int], exit_point: tuple[int,int]) -> list[str]:
    result = maze_to_hex(grid)
    result.append(f"\n{star_point[0]},{star_point[1]}")
    result.append(f"{exit_point[0]},{exit_point[1]}")

    return result