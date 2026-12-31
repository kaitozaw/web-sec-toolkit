# SQL injection attack, listing the database contents

https://portswigger.net/web-security/sql-injection/examining-the-database/lab-listing-database-contents-oracle
https://portswigger.net/web-security/sql-injection/examining-the-database/lab-listing-database-contents-non-oracle

## Exploit

1. python -m lib.sqli.union <lab-url> --path /filter --param category --mode dump
2. The script prints the users table and its username/password columns; the administrator row is flagged.
3. Log in as administrator with the recovered password.
