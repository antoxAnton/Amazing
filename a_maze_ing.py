import random
import visual
import parser
import exporter
import time

def print_grid(grid: list[list[int]]) -> None:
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
    """Actual printing logo function"""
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

def grid_generator(width: int, height: int, start: list[int], exit: list[int]) -> list[list[int]]:
    width = width * 2 + 1
    height = height * 2 + 1
    grid = [[1] * width for _ in range(height)]
    grid = set_start_end(grid, start, exit)
    if width > 9 and height > 7:
        grid = build_logo(grid)

    visual.frame_render(grid, first_frame=True)     # visualising first frame

    return grid

def set_start_end(grid: list[list[int]], start: list[int], exit: list[int]) -> list[list[int]]:
    y, x = start
    grid[y][x] = 3
    y, x = exit
    grid[y][x] = 9
    return grid

def run_short_way(grid: list[list[int]], stack: list[tuple]) -> list[list[int]]:
    for i in range(1, len(stack)):
        y, x = stack[i]
        if grid[y][x] != 99:
            grid[y][x] = 8
        one_before_y, one_before_x = stack[i-1]
        direction_x = x - one_before_x
        direction_y = y - one_before_y
        x += 1 if direction_x < 0 else (-1 if direction_x > 0 else 0)
        y += 1 if direction_y < 0 else (-1 if direction_y > 0 else 0)

        grid[y][x] = 8
    return grid

def build_perfect_maze(grid: list[list[int]], start: list[int], delay: float, seed: str | None = None) -> list[list[int]]:
    """Backtracker algorithm"""
    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    stack = [tuple(start)]                             # --> start point
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    while stack:
        b, a = stack[-1]
        if grid[b][a] == 99:
            grid = run_short_way(grid, stack)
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

            visual.frame_render(grid)   # visualising current frame
            time.sleep(delay)
                
            grid[current_y + wall_y][current_x + wall_x] = 0
        else:
            # print_grid(grid)
            # visual.frame_render(grid)
            # time.sleep(delay)
            stack.pop()
    return grid

def build_packman_style(grid: list[list[int]], start: list[int], delay: float, seed: str | None = None) -> list[list[int]]:
    """Backtracker algorithm"""
    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    stack = [tuple(start)]                             # --> start point
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    while stack:
        b, a = stack[-1]
        if grid[b][a] == 99:
            grid = run_short_way(grid, stack)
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
            # print_grid(grid)
            new_directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]
            closed_walls = []
            behind_wall = []
            # print("CHECK====")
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
                    # print(new_neighbors)
            if len(closed_walls) == 3 and len(behind_wall) > 0:
                new_y, new_x = rng.choice(behind_wall)
                grid[new_y][new_x] = 0

            stack.pop()
        visual.frame_render(grid)   # visualising current frame
        time.sleep(delay)
    return grid


def merge_first_line(grid: list[list[int]], line: int, rng: random.Random) -> list[list[int]]:
    for i in range(1, len(grid[0]) - 2, 2):     # random decide wich cells will be merged
        if rng.choice([True, False]):
            grid[line][i + 1] = 0
            id_tmp = grid[line][i + 2]
            for a in range(i + 2, len(grid[0]), 2):
                if id_tmp == grid[line][a]:
                    grid[line][a] = grid[line][a - 2]

    south_wall = 0
    for i in range(1, len(grid[0]) - 2, 2):     # random, or not, decide wich soth_wall of serie will be open
        if (grid[line][i] != grid[line][i + 2] ) and south_wall == 0:
            grid[line + 1][i] = 0
        else:
            if rng.choice([True, False]):
                grid[line + 1][i] = 0
                south_wall += 1
        if grid[line][i] != grid[line][i + 2]:
            south_wall = 0
        print(f"{grid[line][i]}, i = {i}, len(grid[0] = {len(grid[0])})")
    if south_wall == 0:
        grid[line + 1][i + 2] = 0



    print("merge_first_line print")
    print_grid(grid)
    # visual.visual_generator(grid)

    return grid


def generate_row(grid: list[list[int]], current_row: int, rng: random.Random) -> list[list[int]]:
    last_id = grid[current_row - 2][len(grid[0]) - 2]
    un_id = last_id + 1
    print(un_id)
    for i in range(1, len(grid[0]), 2):
        if (grid[current_row - 1][i] == 0):
            grid[current_row][i] = grid[current_row - 2][i]
        else:
            grid[current_row][i] = un_id
            un_id += 1

    return grid

def merge(grid: list[list[int]], line: int, rng: random.Random) -> list[list[int]]:
    for i in range(1, len(grid[0]) - 2, 2):     # random decide wich cells will be merged
        if grid[line][i] != grid[line][i + 2]:
            if rng.choice([True, False]):
                grid[line][i + 1] = 0
                id_tmp = grid[line][i + 2]
                for a in range(i + 2, len(grid[0]), 2):
                    if id_tmp == grid[line][a]:
                        grid[line][a] = grid[line][a - 2]

    south_wall = 0
    for i in range(1, len(grid[0]) - 2, 2):     # random, or not, decide wich soth_wall of serie will be open
        if (grid[line][i] != grid[line][i + 2]) and south_wall == 0:
            grid[line + 1][i] = 0
        else:
            if rng.choice([True, False]):
                grid[line + 1][i] = 0
                south_wall += 1
        if grid[line][i] != grid[line][i + 2]:
            south_wall = 0
    if south_wall == 0:
        grid[line + 1][i + 2] = 0



    print("merge print")
    print_grid(grid)
    # visual.visual_generator(grid)

    return grid

def eller_algorithm(grid: list[list[int]], start: list[int], seed: str | None = None) -> list[list[int]]:
    if seed is None:
        rng = random.Random()
    else:
        rng = random.Random(seed)
    line = 1
    for i in range(1, len(grid[0]), 2):
        if grid[line][i] not in (3, 9, 99, 42):
            grid[line][i] = i - 1
    print_grid(grid)
    grid = merge_first_line(grid, line, rng)
    for i in range(3, len(grid) - 2, 2):
        grid = generate_row(grid, i, rng)
        grid = merge(grid, i, rng)

    visual.visual_generator(grid)


    return grid
    



def write_to_file(hexa: list[str], file_name: str) -> None:
    with open(file_name, 'w') as stream:
        for line in hexa:
            stream.write(f"{line}\n")

if __name__ == "__main__":
    params = parser.read_file()
    print(params)
    x, y = params.entry
    start_point = [y*2 + 1, x*2 + 1]
    x, y = params.exit
    exit_point = [y*2 + 1, x*2 + 1]
    while True:
        grid = grid_generator(params.width, params.height, start_point, exit_point)

    # grid = eller_algorithm(grid, start_point, params.seed) <====
        if params.perfect is True:
            grid = build_perfect_maze(grid, start_point, params.delay, params.seed)
        else:
            grid = build_packman_style(grid, start_point, params.delay, params.seed)
        # print_grid(grid)
        hexa = exporter.make_file(grid, params.entry, params.exit)
        write_to_file(hexa, params.output_file)
        # print(hexa)
        visual.visual_generator(grid)
