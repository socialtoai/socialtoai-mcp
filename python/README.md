# socialtoai-mcp

<!-- mcp-name: com.socialtoai/socialtoai -->

Run [SocialToAI](https://socialtoai.com) as a local (stdio) MCP server. It lets Claude, Cursor, Codex, VS Code, Windsurf, Cline or any MCP client read publicly visible social media content: posts, comments, profiles and trending boards from 18 platforms, including Reddit, TikTok, Instagram, X, YouTube, LinkedIn, Xiaohongshu (RedNote), Douyin, Weibo and Bilibili. Every answer links back to its source posts.

This package is a thin relay: it passes MCP messages between your client and the hosted server at `https://mcp.socialtoai.com/mcp`, adding your API key to each request. The tools, prices and data are the same as the hosted server.

## Do you need it?

- **Your client can sign in with OAuth** (Claude, ChatGPT, Claude Code, Codex, Cursor): you don't. Connect it to `https://mcp.socialtoai.com/mcp` and sign in. Steps: https://socialtoai.com/mcp/
- **Your client only runs local (stdio) servers**, or you prefer an API key in your config: use this package.

## Get a key

Sign up at https://socialtoai.com/sign-in/ (new accounts start with 100 credits, no card), then create a key at https://socialtoai.com/console/keys/. Keys start with `stai_live_`. Keep the key out of shared files and screenshots.

## Connect

Claude Code:

```bash
claude mcp add socialtoai -e SOCIALTOAI_API_KEY=stai_live_... -- uvx socialtoai-mcp
```

Codex (`~/.codex/config.toml`):

```toml
[mcp_servers.socialtoai]
command = "uvx"
args = ["socialtoai-mcp"]
env = { SOCIALTOAI_API_KEY = "stai_live_..." }
```

Cursor, Claude Desktop, Windsurf, Cline and other clients that use a JSON config:

```json
{
  "mcpServers": {
    "socialtoai": {
      "command": "uvx",
      "args": ["socialtoai-mcp"],
      "env": { "SOCIALTOAI_API_KEY": "stai_live_..." }
    }
  }
}
```

Requires Python 3.9 or later and no other packages. With [uv](https://docs.astral.sh/uv/) installed, `uvx` fetches and runs it; or `pip install socialtoai-mcp` and use `socialtoai-mcp` as the command.

## What it costs

Each tool call is billed in prepaid credits; credits start at $10 and do not expire. Failed calls are not charged; an empty result is charged like any other call. Current prices for every action: https://socialtoai.com/pricing/ and, without a key, https://api.socialtoai.com/v1/capabilities

## Errors

- `SocialToAI rejected the API key`: the key is missing, mistyped or revoked. Nothing was charged. Set `SOCIALTOAI_API_KEY` to a key from the console.
- Other failures are passed through from the hosted server with its message.

Logs go to stderr; stdout carries only MCP messages.

## Environment

| Variable | Required | What it does |
| --- | --- | --- |
| `SOCIALTOAI_API_KEY` | yes | Your SocialToAI API key |
| `SOCIALTOAI_MCP_URL` | no | Override the server address (default `https://mcp.socialtoai.com/mcp`) |

## Links

- Hosted MCP server and client steps: https://socialtoai.com/mcp/
- Docs: https://socialtoai.com/docs/
- Privacy: https://socialtoai.com/privacy/
- Support: support@socialtoai.com

MIT License.
