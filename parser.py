import sys
from enum import Enum
from typing import Annotated, Optional, Any

try:
    from pydantic import BaseModel, Field, ValidationError, model_validator
except ModuleNotFoundError as e:
    print(f"{e}. To install missing module enter:\n pip install pydantic ")
    print("...exiting program")
    exit(1)


class Params(Enum):
    WIDTH = "WIDTH"
    HEIGHT = "HEIGHT"
    ENTRY = "ENTRY"
    EXIT = "EXIT"
    OUTPUT_FILE = "OUTPUT_FILE"
    PERFECT = "PERFECT"
    SEED = "SEED"
    DELAY = "DELAY"
    ALGORITHM = "ALGORITHM"


class Parameters(BaseModel):
    width: int = Field(ge=2)
    height: int = Field(ge=2)
    entry: tuple[
        Annotated[int, Field(ge=0, description="x_entry")],
        Annotated[int, Field(ge=0, description="y_entry")],
    ]
    exit: tuple[
        Annotated[int, Field(ge=0, description="x_exit")],
        Annotated[int, Field(ge=0, description="y_exit")],
    ]
    output_file: str = Field(min_length=1)
    perfect: bool
    seed: Optional[str] = None
    delay: float = Field(default=0.02, ge=0)
    algorithm: Optional[str] = Field(default=None)

    @model_validator(mode="after")
    def basic_rules(self) -> "Parameters":
        if self.entry[0] >= self.width or self.entry[1] >= self.height:
            raise ValueError("Entry coordinats outside Maze borders")
        if self.exit[0] >= self.width or self.exit[1] >= self.height:
            raise ValueError("Exit coordinats outside Maze borders")
        if self.entry == self.exit:
            raise ValueError("Entry and Exit coordinats are same")
        if self.algorithm is not None and (self.algorithm not in ("BTA", "Kruskal")):
            raise ValueError("Type of algorith, if not None, must be 'BTA' or Kruskal")
        
        return self


def fill_values(reading: str) -> Parameters:
    result = reading.splitlines()
    parameters: dict[str, Any] = {}
    valid_keys = {p.value for p in Params}

    for i in result:
        line = i.strip()
        if not line or line.startswith('#'):
            continue
        if '=' not in line:
            raise ValueError(f"Incompatible format ('=' is missing): {line}")
        key, value = line.split('=', 1)
        key = key.strip()
        value = value.strip()

        if key not in valid_keys:
            raise ValueError(f"Invalid key: '{key}' in line '{line}'")
        if key in parameters:
            raise ValueError(f"Duplicate key: '{key}'")
        parameters[key] = value

    # Check required keys exist before passing to Parameters
    entry_raw = parameters.get(Params.ENTRY.value)
    exit_raw = parameters.get(Params.EXIT.value)
                    
    data_to_check: dict[str, Any] = {
        "width": parameters.get(Params.WIDTH.value),
        "height": parameters.get(Params.HEIGHT.value),
        "entry": tuple(entry_raw.split(',')) if entry_raw else None,
        "exit": tuple(exit_raw.split(',')) if exit_raw else None,
        "output_file": parameters.get(Params.OUTPUT_FILE.value),
        "perfect": parameters.get(Params.PERFECT.value),
        "seed": parameters.get(Params.SEED.value) or None,
        "algorithm": parameters.get(Params.ALGORITHM.value)
    }
    if Params.DELAY.value in parameters:
        data_to_check["delay"] = parameters.get(Params.DELAY.value)
    # print(maze)
    return Parameters.model_validate(data_to_check)


def read_file() -> Parameters:
# Default use of config.txt if no file provided
    if (len(sys.argv) == 1):
        try:
            with open("config.txt", 'r') as stream:
                reading = stream.read()
        except FileNotFoundError as e:
            print(f"No <file_name> provided, a default: {e}")
            exit(1)
        except PermissionError as e:
            print(e)
            exit(1)

# File name provided:
    elif (len(sys.argv) != 2):
        print("Usage: *.txt <file> as config file")
        exit(1)
    else:
        try:
            with open(sys.argv[1], 'r') as stream:
                reading = stream.read()
        except (FileNotFoundError, PermissionError,
                IsADirectoryError, OSError) as e:
            print(f"{e} \n Exiting...")
            exit(1)
    try:
        result = fill_values(reading)
    except ValidationError as e:
        for err in e.errors(include_url=False):
            if (err["loc"]):
                field = ".".join(str(x) for x in err["loc"])
                print(f"Error in '{field}': {err['msg']}")
            else:
                print(err["msg"])
        print("... Exiting")
        exit(1)
    except ValueError as e:
        print(f"Error: {e}\n... Exiting")
        exit(1)
    return(result)
