"""Create an object, using MazeGenerator and parameters from config.txt.

Iterate through all steps of creating a maze, each step is a visualised frame.
Finished Visualisation shows the algorithm's work.
"""
import time
import sys

# import visual
import visual_mlx
import parser
import exporter
from mazegen import MazeGenerator


def write_to_file(hexa: list[str], file_name: str) -> None:
    """Write list of strings that represent finished output, to file."""
    with open(file_name, 'w') as stream:
        for line in hexa:
            stream.write(f"{line}\n")


if __name__ == "__main__":
    while True:
        params = parser.read_file()
        try:
            maze = MazeGenerator(
                width=params.width,
                height=params.height,
                entry=params.entry,
                exit=params.exit,
                seed=params.seed,
                perfect=params.perfect,
                algorithm=params.algorithm,
            )
        except ValueError as e:
            print(f"Parameters error: {e}")
            sys.exit(1)
        for step_idx, current_grid in enumerate(maze.generate_steps()):
            #visual.frame_render(
           #        current_grid, maze.messages, first_frame=(step_idx == 0),
          #    )
         #   time.sleep(params.delay)
            pass
        hexa = exporter.make_file(maze.grid, params.entry, params.exit)
        write_to_file(hexa, params.output_file)
        #visual.visual_generator(maze.grid, maze.messages)
        visual_mlx.visual_generator(maze.grid)
