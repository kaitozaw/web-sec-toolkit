# Information disclosure

## Burp Scanner (Professional)

1. Dashboard → New scan → Crawl and audit; enter the lab URL (add credentials under Application login if you have them) and start the scan.
2. For a single request: right-click it in Proxy history → Do active scan.
3. Read the findings in Target → Site map → Issues.
4. For unlinked content and comments: right-click the host in Site map → Engagement tools → Discover content / Find comments.

## Common sources

- **Files for web crawlers**: `/robots.txt` and `/sitemap.xml` list paths the site doesn't link to.
- **Directory listings**: a directory with no index page lists its files, including temp files and crash dumps.
- **Developer comments**: HTML comments left in production hint at hidden paths or logic.
- **Error messages**: an unexpected type or value (e.g. `productId=abc`) triggers a stack trace with technology and version.
- **Debugging data**: debug pages and logs (e.g. `/cgi-bin/phpinfo.php`) leak session variables, hostnames, credentials and keys.
- **User account pages**: changing the user parameter (e.g. `?user=carlos`) returns another user's email or API key (→ `access-control.md`).
- **Backup files**: `file.php~` or `file.php.bak` returns source code as text instead of executing it.
- **Insecure configuration**: leftover debug features, e.g. `TRACE /` echoes the request with internal headers added by the proxy.
- **Version control history**: if `/.git/` is exposed, run `wget -r <lab-url>/.git/`, then `git log -p` to find secrets in the diffs.
