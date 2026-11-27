#!/usr/bin/env python3
"""Child process for sandbox execution. Reads one JSON payload on stdin, writes one JSON result on stdout."""
from __future__ import annotations

import builtins as real_builtins
import contextlib
import io
import json
import resource
import sys
import traceback

# Learner-visible modules plus harmless stdlib modules that NumPy imports internally.
ALLOWED_MODULES = {
    "math", "random", "numpy", "collections", "itertools", "functools",
    "statistics", "dataclasses", "typing", "copy", "string", "heapq", "bisect",
    "datetime", "decimal", "numbers", "abc", "types", "operator", "re",
    "warnings", "struct", "copyreg", "enum", "uuid", "weakref", "contextlib",
}


class LimitedStdout(io.StringIO):
    def __init__(self, limit: int = 20_000):
        super().__init__()
        self.limit = limit

    def write(self, s: str) -> int:
        remaining = self.limit - len(self.getvalue())
        if remaining > 0:
            super().write(s[:remaining])
        return len(s)


def apply_limits(memory_mb: int) -> None:
    def limit(res, soft, hard):
        try:
            resource.setrlimit(res, (soft, hard))
        except (ValueError, OSError):
            pass

    limit(resource.RLIMIT_CPU, 5, 6)
    bytes_mem = max(256, int(memory_mb)) * 1024 * 1024
    limit(resource.RLIMIT_AS, bytes_mem, bytes_mem)
    limit(resource.RLIMIT_FSIZE, 1_048_576, 1_048_576)
    limit(resource.RLIMIT_CORE, 0, 0)
    limit(resource.RLIMIT_NOFILE, 64, 64)
    # RLIMIT_NPROC is deliberately NOT applied: OpenBLAS needs a few threads at
    # import time and a too-small process limit breaks NumPy in confusing ways.
    # Thread counts are capped through environment variables in the parent.


def build_builtins(capture):
    names = [
        "abs", "all", "any", "bin", "bool", "bytes", "callable", "chr", "dict",
        "divmod", "enumerate", "filter", "float", "format", "frozenset", "hash",
        "hex", "int", "isinstance", "issubclass", "iter", "len", "list", "map",
        "max", "min", "next", "oct", "ord", "pow", "print", "range", "repr",
        "reversed", "round", "set", "slice", "sorted", "str", "sum", "tuple",
        "zip", "True", "False", "None", "Ellipsis", "NotImplemented",
        "ArithmeticError", "AssertionError", "AttributeError", "Exception",
        "IndexError", "KeyError", "NameError", "RuntimeError", "StopIteration",
        "TypeError", "ValueError", "ZeroDivisionError", "TimeoutError",
    ]
    safe = {name: getattr(real_builtins, name) for name in names if hasattr(real_builtins, name)}

    def safe_import(name, globals=None, locals=None, fromlist=(), level=0):
        root = name.split(".")[0]
        if level or root not in ALLOWED_MODULES:
            raise ImportError(f"import of '{name}' is not permitted in the sandbox")
        return real_builtins.__import__(name, globals, locals, fromlist, level)

    safe["__import__"] = safe_import
    safe["print"] = lambda *args, **kwargs: print(*args, **kwargs)
    return safe


def main() -> None:
    try:
        payload = json.loads(sys.stdin.read())
    except Exception as exc:
        print(json.dumps({"stdout": "", "error": f"invalid payload: {exc}", "results": []}))
        return

    apply_limits(int(payload.get("memory_mb", 512)))
    code = payload.get("code", "")
    tests = payload.get("tests", [])
    function_name = payload.get("function_name")

    capture = LimitedStdout()
    namespace = {"__name__": "__learner__", "__builtins__": build_builtins(capture)}
    error = ""
    try:
        with contextlib.redirect_stdout(capture):
            exec(compile(code, "<learner>", "exec"), namespace)
    except Exception:
        error = traceback.format_exc(limit=3)[-2000:]

    results = []
    if not error:
        if function_name and not callable(namespace.get(function_name)):
            error = f"Required function '{function_name}' was not defined."
        else:
            for test in tests:
                name = str(test.get("name", "test"))
                test_code = str(test.get("code", ""))
                test_ns = dict(namespace)
                try:
                    with contextlib.redirect_stdout(capture):
                        exec(compile(test_code, f"<{name}>", "exec"), test_ns)
                    results.append({"name": name, "passed": True, "error": ""})
                except AssertionError as exc:
                    results.append({"name": name, "passed": False, "error": f"AssertionError: {exc}"})
                except Exception:
                    results.append({"name": name, "passed": False, "error": traceback.format_exc(limit=2)[-1200:]})

    print(json.dumps({"stdout": capture.getvalue(), "error": error, "results": results}))


if __name__ == "__main__":
    main()
