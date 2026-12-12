"""Local (stdio) MCP server for SocialToAI.

It relays every MCP message between your client (stdin/stdout) and the hosted
server at https://mcp.socialtoai.com/mcp, adding your API key to each request.
Logs go to stderr only; stdout carries MCP messages. Standard library only.
"""

from __future__ import annotations

import json
import os
import sys
import threading
import urllib.error
import urllib.request

__version__ = "0.1.0"

HELP = f"""socialtoai-mcp {__version__}

Runs SocialToAI as a local (stdio) MCP server.

  SOCIALTOAI_API_KEY   required. Create one at https://socialtoai.com/console/keys/
                       (new accounts get 100 free credits, no card).

Example (Claude Code):
  claude mcp add socialtoai -e SOCIALTOAI_API_KEY=stai_live_... -- uvx socialtoai-mcp

A client that can sign in with OAuth (Claude, ChatGPT, Codex, Cursor) can skip this
package and connect to https://mcp.socialtoai.com/mcp directly."""

UNAUTHORIZED = (
    "SocialToAI rejected the API key (missing, mistyped or revoked). Set SOCIALTOAI_API_KEY "
    "to a key from https://socialtoai.com/console/keys/. Nothing was charged."
)


def log(*parts: object) -> None:
    print("[socialtoai-mcp]", *parts, file=sys.stderr, flush=True)


class Relay:
    def __init__(self, url: str, key: str) -> None:
        self.url = url
        self.key = key
        self.session_id: str | None = None
        self.protocol_version: str | None = None
        self.out_lock = threading.Lock()

    def emit(self, message: dict) -> None:
        line = json.dumps(message, ensure_ascii=False, separators=(",", ":"))
        with self.out_lock:
            sys.stdout.write(line + "\n")
            sys.stdout.flush()

    def headers(self) -> dict:
        h = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": f"socialtoai-mcp/{__version__} (stdio; python)",
        }
        if self.key:
            h["Authorization"] = f"Bearer {self.key}"
        if self.session_id:
            h["Mcp-Session-Id"] = self.session_id
        if self.protocol_version:
            h["MCP-Protocol-Version"] = self.protocol_version
        return h

    def error_reply(self, msg_id: object, text: str, unauthorized: bool) -> dict:
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "error": {
                "code": -32001,
                "message": UNAUTHORIZED if unauthorized else f"SocialToAI request failed: {text}",
            },
        }

    def forward(self, message: dict) -> None:
        is_request = "method" in message and "id" in message
        method = message.get("method")
        body = json.dumps(message).encode()
        req = urllib.request.Request(self.url, data=body, headers=self.headers(), method="POST")
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                sid = resp.headers.get("Mcp-Session-Id")
                if sid:
                    self.session_id = sid
                ctype = resp.headers.get("Content-Type", "")
                if "text/event-stream" in ctype:
                    self.read_sse(resp, method)
                else:
                    raw = resp.read()
                    if raw.strip():
                        self.deliver(json.loads(raw), method)
        except urllib.error.HTTPError as err:
            text = err.read().decode("utf-8", "replace")
            unauthorized = err.code == 401 or '"code":"unauthorized"' in text
            if is_request:
                self.emit(self.error_reply(message["id"], f"HTTP {err.code} {text[:500]}", unauthorized))
            else:
                log(f"HTTP {err.code} for {method}: {text[:300]}")
        except Exception as err:  # network errors, bad JSON
            if is_request:
                self.emit(self.error_reply(message["id"], str(err), False))
            else:
                log(f"{method}: {err}")

    def read_sse(self, resp, method: str | None) -> None:
        data: list[str] = []
        for raw in resp:
            line = raw.decode("utf-8").rstrip("\r\n")
            if line == "":
                if data:
                    self.deliver(json.loads("\n".join(data)), method)
                    data = []
            elif line.startswith("data:"):
                data.append(line[5:].lstrip())
        if data:
            self.deliver(json.loads("\n".join(data)), method)

    def deliver(self, payload, method: str | None) -> None:
        for msg in payload if isinstance(payload, list) else [payload]:
            if method == "initialize" and isinstance(msg, dict):
                version = (msg.get("result") or {}).get("protocolVersion")
                if version:
                    self.protocol_version = version
            self.emit(msg)

    def close(self) -> None:
        if not self.session_id:
            return
        req = urllib.request.Request(self.url, headers=self.headers(), method="DELETE")
        try:
            urllib.request.urlopen(req, timeout=5).close()
        except Exception:
            pass


def main() -> None:
    args = sys.argv[1:]
    if "--version" in args or "-v" in args:
        print(__version__)
        return
    if "--help" in args or "-h" in args:
        print(HELP)
        return
    url = os.environ.get("SOCIALTOAI_MCP_URL", "https://mcp.socialtoai.com/mcp")
    key = os.environ.get("SOCIALTOAI_API_KEY", "").strip()
    if not key:
        log("SOCIALTOAI_API_KEY is not set. Create a key at https://socialtoai.com/console/keys/ and pass it in the environment.")
    relay = Relay(url, key)
    threads: list[threading.Thread] = []
    try:
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                message = json.loads(line)
            except json.JSONDecodeError:
                log("ignored a line that is not JSON")
                continue
            if not isinstance(message, dict) or message.get("method") == "initialize" or "id" not in message:
                # initialize opens the session; notifications are quick and keep their order
                relay.forward(message)
                continue
            t = threading.Thread(target=relay.forward, args=(message,), daemon=True)
            t.start()
            threads.append(t)
            threads = [x for x in threads if x.is_alive()]
    except KeyboardInterrupt:
        pass
    for t in threads:
        t.join(timeout=30)
    relay.close()


if __name__ == "__main__":
    main()
