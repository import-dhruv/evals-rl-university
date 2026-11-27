"""Sandbox safety and execution tests."""
from __future__ import annotations

import pytest

from app.core.sandbox import SandboxError, execute, validate_code


def test_valid_code_runs():
    out = execute("print('hello'); result = 6 * 7\nprint(result)", timeout=5)
    assert out["error"] == ""
    assert "hello" in out["stdout"]
    assert "42" in out["stdout"]


def test_numpy_is_available_under_limits():
    out = execute("import numpy as np\nprint(np.array([1,2,3]).sum())", timeout=8)
    assert out["error"] == "", out
    assert "6" in out["stdout"]


def test_hidden_tests_run():
    out = execute(
        "def add(a,b): return a+b",
        tests=[{"name": "basic", "code": "assert add(2,3) == 5"}],
        function_name="add",
    )
    assert out["results"] == [{"name": "basic", "passed": True, "error": ""}]


@pytest.mark.parametrize("code", [
    "import os",
    "import subprocess",
    "from pathlib import Path",
    "open('/etc/passwd')",
    "().__class__.__bases__",
    "eval('1+1')",
    "getattr(object, 'x')",
    "async def f(): pass",
])
def test_dangerous_code_rejected(code):
    with pytest.raises(SandboxError):
        validate_code(code)


def test_infinite_loop_is_terminated():
    out = execute("while True:\n    pass", timeout=2)
    assert out["exit_code"] != 0
    assert "timed out" in out["error"].lower() or out["exit_code"] == -9


def test_missing_function_is_reported():
    out = execute("x = 1", tests=[{"name": "t", "code": "assert True"}], function_name="solve")
    assert "not defined" in out["error"]
