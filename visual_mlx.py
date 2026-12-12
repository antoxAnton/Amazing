from mlx.mlx import Mlx
from mazegen import MazeGenerator

palette1 = {
    0: 0xFFF1E8D5,
    1: 0xFF344B42,
    3: 0xFF789B72,
    9: 0xFFB64B42,
    8: 0xFFD6B66C,
    42: 0xFF77758D,
}

palette2 = {
    0: 0xFF202B38,
    1: 0xFF526D82,
    3: 0xFF8FBFA0,
    9: 0xFFDF806F,
    8: 0xFF73D2DE,
    42: 0xFFA59BBE,
}

palette3 = {
    0: 0xFFE8DEC9,
    1: 0xFF243B53,
    3: 0xFF729B79,
    9: 0xFFA83C3C,
    8: 0xFFD97932,
    42: 0xFF8C8B83,
}

PALETTES = [palette1, palette2, palette3]
color_idx = 0
CELL_SIZE = 20





m = Mlx()
mlx_ptr = m.mlx_init()

if mlx_ptr is None:
    raise RuntimeError("mlx_init() failed")
win_ptr = m.mlx_new_window(mlx_ptr, 200, 200, "test")
if win_ptr is None:
    raise RuntimeError("mlx_new_window() failed")


def handle_key(keynum, grid)-> None:
    global color_idx
    if keynum == 65307: 
        m.mlx_loop_exit(mlx_ptr)
    elif keynum == 99:
        color_idx = (color_idx + 1) % len(PALETTES)
        draw_maze(grid)
    


def draw_square(x: int, y: int, size: int, color: int)-> None:
    for py in range(y, y+size):
        for px in range(x, x+size):
            m.mlx_pixel_put(mlx_ptr, win_ptr, px, py, color)

def draw_maze(grid: list[list[int]])-> None:
    for y, row in enumerate(grid):
        for x, column in enumerate(row):
            color = PALETTES[color_idx][column]
            draw_square(x * CELL_SIZE,  y * CELL_SIZE, CELL_SIZE, color)




def main() -> None:
   
    #draw_square(1, 1, 10, 0xFFFF0000)
    #draw_square(50, 100, 10, BLUE)
    maze = MazeGenerator(4, 4, (0,0), (3,3))

    grid = maze.generate()
    m.mlx_key_hook(win_ptr, handle_key, grid)
    draw_maze(grid)

    m.mlx_loop(mlx_ptr)



if __name__=="__main__":
    main()