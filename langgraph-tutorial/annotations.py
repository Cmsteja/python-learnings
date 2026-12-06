from typing import TypedDict
from typing import Union
from typing import Optional
from typing import Any
class Movie(TypedDict):
    name: str
    year: int

def square(x: Union[int, float]):
    return x ** 2

def optional(name: Optional[str]):
    if name is None:
        print("Name is required")
    else:
        print(name)

def print_value(x: Any):
    print(x)


if __name__ == '__main__':
    movie = Movie(name="", year=1999)
    print(movie)