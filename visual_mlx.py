from mlx.mlx import Mlx

RED = 0xFFFF0000
GREEN = 0xFF00FF00
BLUE = 0xFF0000FF

m = Mlx()
mlx_ptr = m.mlx_init()

if mlx_ptr is None:
    raise RuntimeError("mlx_init() failed")
win_ptr = m.mlx_new_window(mlx_ptr, 200, 200, "test")
if win_ptr is None:
    raise RuntimeError("mlx_new_window() failed")


def close_window(keynum, mystuff)-> None:
    m.mlx_loop_exit(mlx_ptr)

def draw_square(x: int, y: int, size: int, color: int)-> None:
    for py in range(y, y+size):
        for px in range(x, x+size):
            m.mlx_pixel_put(mlx_ptr, win_ptr, px, py, color)



m.mlx_key_hook(win_ptr, close_window, None)

draw_square(1, 1, 10, 0xFFFF0000)
draw_square(50, 100, 10, BLUE)


m.mlx_loop(mlx_ptr)