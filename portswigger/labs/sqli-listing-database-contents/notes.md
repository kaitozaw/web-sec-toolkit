# SQL injection attack, listing the database contents

https://portswigger.net/web-security/sql-injection/examining-the-database/lab-listing-database-contents-oracle
https://portswigger.net/web-security/sql-injection/examining-the-database/lab-listing-database-contents-non-oracle

## Exploit

1. python portswigger/labs/sqli-listing-database-contents/solve.py <lab-url>
   (optionally `--dialect oracle|mysql|mssql|postgres` to skip detection)
2. The script prints the users table, its username/password columns, and every
   username:password pair; the administrator row is flagged.
3. Log in as administrator with the recovered password.
