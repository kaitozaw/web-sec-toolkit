# SQL injection attack, querying the database type and version

https://portswigger.net/web-security/sql-injection/examining-the-database/lab-querying-database-version-oracle
https://portswigger.net/web-security/sql-injection/examining-the-database/lab-querying-database-version-mysql-microsoft

## Exploit

1. python portswigger/labs/sqli-query-database-type/solve.py <lab-url>
   (optionally `--dialect oracle|mysql|mssql|postgres` to skip detection)
2. The database version is printed to the terminal.
