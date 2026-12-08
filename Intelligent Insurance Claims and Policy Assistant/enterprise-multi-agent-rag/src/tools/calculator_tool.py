"""Safe arithmetic calculator tool."""

import ast
import operator
from typing import Any

from src.tools.base_tool import BaseTool


class CalculatorTool(BaseTool):
    name = "calculator"
    description = "Safely evaluate basic arithmetic expressions."

    _OPS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }

    def _eval_node(self, node: ast.AST) -> float:
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in self._OPS:
            return self._OPS[type(node.op)](self._eval_node(node.left), self._eval_node(node.right))
        raise ValueError("Unsupported expression.")

    def run(self, expression: str = "0", **kwargs: Any) -> dict[str, Any]:
        tree = ast.parse(expression, mode="eval")
        return {"result": self._eval_node(tree.body)}
