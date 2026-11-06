from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Dialect:
    name: str
    concat_tmpl: str
    length: str
    substr: str
    ascii: str
    from_dual: str
    error_expr: str
    comment: str

    def concat(self, *parts: str) -> str:
        it = iter(parts)
        expr = next(it)
        for part in it:
            expr = self.concat_tmpl.format(a=expr, b=part)
        return expr


ORACLE = Dialect(
    name="oracle",
    concat_tmpl="{a}||{b}",
    length="LENGTH",
    substr="SUBSTR",
    ascii="ASCII",
    from_dual=" FROM dual",
    error_expr="TO_CHAR(1/0)",
    comment="--",
)

MSSQL = Dialect(
    name="mssql",
    concat_tmpl="{a}+{b}",
    length="LEN",
    substr="SUBSTRING",
    ascii="ASCII",
    from_dual="",
    error_expr="CAST(1/0 AS VARCHAR)",
    comment="--",
)

POSTGRES = Dialect(
    name="postgres",
    concat_tmpl="{a}||{b}",
    length="LENGTH",
    substr="SUBSTR",
    ascii="ASCII",
    from_dual="",
    error_expr="CAST(1/0 AS TEXT)",
    comment="--",
)

MYSQL = Dialect(
    name="mysql",
    concat_tmpl="CONCAT({a},{b})",
    length="LENGTH",
    substr="SUBSTRING",
    ascii="ASCII",
    from_dual="",
    error_expr="(SELECT 1 UNION SELECT 2)",
    comment="-- ",
)

BY_NAME = {d.name: d for d in (ORACLE, MSSQL, POSTGRES, MYSQL)}
