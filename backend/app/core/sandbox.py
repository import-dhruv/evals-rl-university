"""Untrusted learner code execution.

Layer 1: static AST validation (no dangerous imports, builtins or dunder traversal).
Layer 2: isolated interpreter process with restricted builtins and OS resource limits.
Layer 3: wall-clock timeout and output truncation in the parent.

This is defence-in-depth for a local learning platform, NOT a hardened security
boundary. See ARCHITECTURE.md §6 for production requirements.
"""
from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

from ..config import settings

ALLOWED_MODULES = {
    "math", "random", "numpy", "collections", "itertools", "functools",
    "statistics", "dataclasses", "typing", "copy", "string", "heapq", "bisect",
}
BLOCKED_NAMES = {
    "eval", "exec", "compile", "open", "input", "__import__", "globals", "locals",
    "vars", "dir", "breakpoint", "help", "getattr", "setattr", "delattr", "exit",
    "quit", "memoryview", "classmethod", "staticmethod", "super", "object",
}
MAX_AST_NODES = 5000
RUNNER = Path(__file__).with_name("sandbox_runner.py")


class SandboxError(ValueError):
    pass


def validate_code(code: str) -> None:
    if not isinstance(code, str):
        raise SandboxError("code must be a string")
    if len(code) > 50_000:
        raise SandboxError("code exceeds 50,000 characters")
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        raise SandboxError(f"SyntaxError: {exc.msg} (line {exc.lineno})") from exc
    nodes = list(ast.walk(tree))
    if len(nodes) > MAX_AST_NODES:
        raise SandboxError("program is too large")
    for node in nodes:
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_MODULES:
                    raise SandboxError(f"import of '{alias.name}' is not permitted")
        elif isinstance(node, ast.ImportFrom):
            module = (node.module or "").split(".")[0]
            if module not in ALLOWED_MODULES:
                raise SandboxError(f"import from '{node.module}' is not permitted")
        elif isinstance(node, ast.Attribute):
            if node.attr.startswith("__"):
                raise SandboxError(f"dunder attribute '{node.attr}' is not permitted")
        elif isinstance(node, ast.Name):
            if node.id.startswith("__") or node.id in BLOCKED_NAMES:
                raise SandboxError(f"name '{node.id}' is not permitted")
        elif isinstance(node, (ast.AsyncFunctionDef, ast.Await, ast.AsyncFor, ast.AsyncWith)):
            raise SandboxError("async constructs are not permitted")


def execute(
    code: str,
    tests: list[dict[str, str]] | None = None,
    function_name: str | None = None,
    timeout: int | None = None,
) -> dict[str, Any]:
    """Execute code in a subprocess. Returns {stdout, error, results, exit_code}."""
    validate_code(code)
    payload = {
        "code": code,
        "tests": tests or [],
        "function_name": function_name,
        "memory_mb": settings.sandbox_memory_mb,
    }
    cmd = [sys.executable, "-I", "-B", str(RUNNER)]
    env = {
        "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
        "PYTHONHASHSEED": "0",
        "LANG": "C.UTF-8",
        "OPENBLAS_NUM_THREADS": "1",
        "OMP_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "NUMEXPR_NUM_THREADS": "1",
    }
    try:
        proc = subprocess.run(
            cmd,
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            timeout=timeout or settings.sandbox_timeout_seconds,
            env=env,
            cwd="/tmp",
        )
    except subprocess.TimeoutExpired:
        return {"stdout": "", "error": "Execution timed out (infinite loop or excessive work)", "results": [], "exit_code": -9}
    if proc.returncode != 0 or not proc.stdout.strip():
        return {
            "stdout": proc.stdout[:20_000],
            "error": (proc.stderr or f"sandbox exited with code {proc.returncode}")[:4000],
            "results": [],
            "exit_code": proc.returncode,
        }
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"stdout": proc.stdout[:20_000], "error": "sandbox returned invalid output", "results": [], "exit_code": -1}
    return {
        "stdout": str(data.get("stdout", ""))[:20_000],
        "error": str(data.get("error", ""))[:4000],
        "results": data.get("results", []),
        "exit_code": 0,
    }
