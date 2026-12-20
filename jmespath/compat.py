from __future__ import annotations

import sys
import inspect
from itertools import zip_longest
from typing import Any, Callable, Iterator, Tuple, TypeVar


text_type = str
string_type = str

_C = TypeVar("_C", bound=type)


def with_str_method(cls: _C) -> _C:
    # In python3, we don't need to do anything, we return a str type.
    return cls

def with_repr_method(cls: _C) -> _C:
    return cls

def get_methods(cls: type) -> Iterator[Tuple[str, Callable[..., Any]]]:
    for name, method in inspect.getmembers(cls, predicate=inspect.isfunction):
        yield name, method
