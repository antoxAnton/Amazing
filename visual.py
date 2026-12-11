r"""Generate frames for 'video effects' and generate final frame with 'menu'.

All visualisation uses 'escape code sequence - '\033',
for changing style of appearance of output on the running code,
and returning to default appearance right after it '\033[0m'.
"""

COLORS = ["\033[47m  \033[0m", "\033[44m  \033[0m", "\033[42m  \033[0m"]
EMPTY = "\033[40m  \033[0m"
START = "\033[45m  \033[0m"
END = "\033[41m  \033[0m"
SHORT = ["\033[40m  \033[0m", "\033[46m  \033[0m"]
LOGO = "\033[43m  \033[0m"


def frame_render(
        maze: list[list[int]],  messages: list[str] | None = None,
        first_frame: bool = False) -> None:
    """Create each frame of maze, without Menu.

    Make an animation, by showing each frame one after another.
    Each frame draws from the upper-left corner of screen,
    except the very first one, which also cleans the screen before.
    """
    color_idx = 0
    short_idx = 0

    print("\033[2J\033[H", end="") if first_frame else print("\033[H", end="")
    wall = COLORS[color_idx]
    short = SHORT[short_idx]
    for row in maze:
        print(
            "".join(wall if cell == 1 else short if cell == 8
                    else LOGO if cell == 42 else EMPTY for cell in row)
            )
    if messages:
        for sms in messages:
            if sms:
                print(sms)


def visual_generator(maze: list[list[int]],
                     messages: list[str] | None = None) -> None:
    """Generating last frame with menu."""
    color_idx = 0
    short_idx = 0
    while True:
        # 1. Clear terminal and move cursor to top-left
        print("\033[2J\033[H", end="")
        # 2. Print the maze line by line
        #   (1 = wall, 0 = path, 2 = start, 3 = end)
        wall = COLORS[color_idx]
        short = SHORT[short_idx]
        for row in maze:
            print(
                "".join(wall if cell == 1 else START if cell == 3
                        else END if cell == 9 else short if cell == 8
                        else LOGO if cell == 42 else EMPTY for cell in row)
                )
        if messages:
            for sms in messages:
                if sms:
                    print(sms)
        # 3. Print menu and wait for user input
        print("\n=== A-Maze-ing ===")
        print("1. Re-generate a new maze")
        print("2. Show / Hide the shortest path")
        print("3. Rotate the wall colours")
        print("4. Quit")
        choice = input("Choice? (1-4): ").strip()
        if choice == "1":
            break
        if choice == "2":
            short_idx = (short_idx + 1) % len(SHORT)
        if choice == "3":
            color_idx = (color_idx + 1) % len(COLORS)
        elif choice == "4":
            exit(0)
