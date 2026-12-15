# from mlx.mlx import Mlx   # B O N U S
# import sys

# palette1 = {
#     0: 0xFFF1E8D5,
#     1: 0xFF344B42,
#     3: 0xFF789B72,
#     9: 0xFFB64B42,
#     8: 0xFFD6B66C,
#     42: 0xFF77758D,
# }

# palette2 = {
#     0: 0xFF202B38,
#     1: 0xFF526D82,
#     3: 0xFF8FBFA0,
#     9: 0xFFDF806F,
#     8: 0xFF73D2DE,
#     42: 0xFFA59BBE,
# }

# palette3 = {
#     0: 0xFFE8DEC9,
#     1: 0xFF243B53,
#     3: 0xFF729B79,
#     9: 0xFFA83C3C,
#     8: 0xFFD97932,
#     42: 0xFF8C8B83,
# }

# PALETTES = [palette1, palette2, palette3]
# color_idx = 0
# CELL_SIZE = 12
# show_solution = True
# regenerate = False
# win_ptr = None

# m = Mlx()
# mlx_ptr = m.mlx_init()

# if mlx_ptr is None:
#     raise RuntimeError("mlx_init() failed")


# def handle_key(keynum: int, grid: list[list[int]]) -> None:
#     """Take in keystrokes and provide different functionalities as:
#     exiting, changing colors, displaying solution path
#     regenerating the maze"""

#     global color_idx, show_solution, regenerate

#     if keynum == 65307:
#         m.mlx_loop_exit(mlx_ptr)
#     elif keynum == 99:
#         color_idx = (color_idx + 1) % len(PALETTES)
#         draw_maze(grid)
#     elif keynum == 115:
#         show_solution = not show_solution
#         draw_maze(grid)
#     elif keynum == 114:
#         regenerate = True
#         m.mlx_loop_exit(mlx_ptr)


# def close_window(param: None) -> None:
#     """Exit the MLX loop to allow the window to close."""
#     m.mlx_loop_exit(mlx_ptr)


# def draw_square(x: int, y: int, size: int, color: int) -> None:
#     """Draw one square using nested loops and pixel put"""
#     for py in range(y, y+size):
#         for px in range(x, x+size):
#             m.mlx_pixel_put(mlx_ptr, win_ptr, px, py, color)


# def draw_maze(grid: list[list[int]]) -> None:
#     """Use draw_square with selected palette and
#     passed grid values to visualize maze and solution"""
#     for y, row in enumerate(grid):
#         for x, cell in enumerate(row):
#             if cell == 8 and not show_solution:
#                 color = PALETTES[color_idx][0]
#             else:
#                 color = PALETTES[color_idx][cell]

#             draw_square(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, color)


# def visual_generator(grid: list[list[int]]) -> None:
#     """Manage the graphical maze visualization,
#     window lifecycle, and event handling."""
#     global win_ptr, regenerate
#     regenerate = False

#     width = len(grid[0]) * CELL_SIZE
#     height = len(grid) * CELL_SIZE

#     win_ptr = m.mlx_new_window(
#         mlx_ptr, width, height, "A-Maze-ing"
#     )
#     if win_ptr is None:
#         raise RuntimeError("mlx_new_window() failed")

#     m.mlx_key_hook(win_ptr, handle_key, grid)
#     m.mlx_hook(win_ptr, 33, 0, close_window, None)

#     draw_maze(grid)
#     m.mlx_loop(mlx_ptr)

#     m.mlx_destroy_window(mlx_ptr, win_ptr)

#     if not regenerate:
#         sys.exit(0)
