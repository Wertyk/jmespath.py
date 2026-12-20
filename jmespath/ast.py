# AST nodes have this structure:
# {"type": <node type>", children: [], "value": ""}

from __future__ import annotations

from typing import Any, Dict


def comparator(name: str, first: Dict[str, Any], second: Dict[str, Any]) -> Dict[str, Any]:
    return {'type': 'comparator', 'children': [first, second], 'value': name}


def current_node() -> Dict[str, Any]:
    return {'type': 'current', 'children': []}


def expref(expression: Dict[str, Any]) -> Dict[str, Any]:
    return {'type': 'expref', 'children': [expression]}


def function_expression(name: str, args: list[Dict[str, Any]]) -> Dict[str, Any]:
    return {'type': 'function_expression', 'children': args, 'value': name}


def field(name: str) -> Dict[str, Any]:
    return {"type": "field", "children": [], "value": name}


def filter_projection(left: Dict[str, Any], right: Dict[str, Any], comparator: Dict[str, Any]) -> Dict[str, Any]:
    return {'type': 'filter_projection', 'children': [left, right, comparator]}


def flatten(node: Dict[str, Any]) -> Dict[str, Any]:
    return {'type': 'flatten', 'children': [node]}


def identity() -> Dict[str, Any]:
    return {"type": "identity", 'children': []}


def index(index: int) -> Dict[str, Any]:
    return {"type": "index", "value": index, "children": []}


def index_expression(children: list[Dict[str, Any]]) -> Dict[str, Any]:
    return {"type": "index_expression", 'children': children}


def key_val_pair(key_name: str, node: Dict[str, Any]) -> Dict[str, Any]:
    return {"type": "key_val_pair", 'children': [node], "value": key_name}


def literal(literal_value: Any) -> Dict[str, Any]:
    return {'type': 'literal', 'value': literal_value, 'children': []}


def multi_select_dict(nodes: list[Dict[str, Any]]) -> Dict[str, Any]:
    return {"type": "multi_select_dict", "children": nodes}


def multi_select_list(nodes: list[Dict[str, Any]]) -> Dict[str, Any]:
    return {"type": "multi_select_list", "children": nodes}


def or_expression(left: Dict[str, Any], right: Dict[str, Any]) -> Dict[str, Any]:
    return {"type": "or_expression", "children": [left, right]}


def and_expression(left: Dict[str, Any], right: Dict[str, Any]) -> Dict[str, Any]:
    return {"type": "and_expression", "children": [left, right]}


def not_expression(expr: Dict[str, Any]) -> Dict[str, Any]:
    return {"type": "not_expression", "children": [expr]}


def pipe(left: Dict[str, Any], right: Dict[str, Any]) -> Dict[str, Any]:
    return {'type': 'pipe', 'children': [left, right]}


def projection(left, right) -> Dict[str, Any]:
    return {'type': 'projection', 'children': [left, right]}


def subexpression(children) -> Dict[str, Any]:
    return {"type": "subexpression", 'children': children}


def slice(start, end, step) -> Dict[str, Any]:
    return {"type": "slice", "children": [start, end, step]}


def value_projection(left: Any, right: Any) -> Dict[str, Any]:
    return {'type': 'value_projection', 'children': [left, right]}
