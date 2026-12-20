from __future__ import annotations

from typing import Any, Optional

from jmespath import parser
from jmespath.visitor import Options

__version__ = '1.1.0'


def compile(expression: str) -> parser.ParsedResult:
    return parser.Parser().parse(expression)


def search(expression: str, data: Any, options: Optional[Options] = None) -> Any:
    return parser.Parser().parse(expression).search(data, options=options)
