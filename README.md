# SocialToAI: social media MCP server

[中文](README.zh.md)

**Social media MCP server: TikTok, Instagram, X (Twitter), Reddit, YouTube, LinkedIn, Facebook, Threads, Pinterest, Telegram, Xiaohongshu (RedNote), Douyin, Weibo, Bilibili, Zhihu, Kuaishou, WeChat Articles and WeChat Channels**, plus the Meta Ad Library and Google Ads Transparency Center. One hosted MCP address and one HTTPS API for public posts, comments, profiles and trending lists. No platform accounts, no cookies, no scraper to run.

SocialToAI is an API and MCP server that lets AI tools read publicly visible social media content (posts, comments, profiles and trends) from 18 platforms. It is billed in prepaid credits, and failed calls are free.

- MCP (Streamable HTTP): `https://mcp.socialtoai.com/mcp`
- REST API: `https://api.socialtoai.com/v1`
- 100 free credits on sign-up, no card. Credits never expire. You pay only for calls that return data.

## Connect in one line

This is a hosted remote server: there is nothing to install. ChatGPT, Claude, Claude Code, Codex and Cursor sign in with OAuth (an email code, then Allow), so no key is copied anywhere. Other clients send an API key in a header.

| Client | How |
| --- | --- |
| Claude Code | `claude mcp add --transport http socialtoai https://mcp.socialtoai.com/mcp`, then `/mcp` → socialtoai → Authenticate |
| Codex | `codex mcp add socialtoai --url https://mcp.socialtoai.com/mcp` (the browser opens to sign in) |
| Cursor | `~/.cursor/mcp.json`: `{"mcpServers":{"socialtoai":{"url":"https://mcp.socialtoai.com/mcp"}}}` |
| Claude (web, desktop) | Customize → Connectors → Add custom connector → `https://mcp.socialtoai.com/mcp` → Connect |
| ChatGPT | Settings → Apps (developer mode) → Create → `https://mcp.socialtoai.com/mcp`, authentication OAuth |
| Any other MCP client | URL `https://mcp.socialtoai.com/mcp`, header `Authorization: Bearer <YOUR_API_KEY>` |

Where nobody can sign in (a server, CI, a script), use an API key. Create one in the [console](https://socialtoai.com/console/keys/?utm_source=github&utm_medium=repository) (it is shown once), keep it in the environment variable `SOCIALTOAI_API_KEY`, and send it in the `Authorization: Bearer` header:

```bash
export SOCIALTOAI_API_KEY="<YOUR_API_KEY>"

# Claude Code, with a key instead of signing in
claude mcp add --transport http socialtoai https://mcp.socialtoai.com/mcp \
  --header "Authorization: Bearer $SOCIALTOAI_API_KEY"
```

```toml
# Codex: ~/.codex/config.toml
[mcp_servers.socialtoai]
url = "https://mcp.socialtoai.com/mcp"
bearer_token_env_var = "SOCIALTOAI_API_KEY"
```

```json
{
  "mcpServers": {
    "socialtoai": {
      "url": "https://mcp.socialtoai.com/mcp",
      "headers": { "Authorization": "Bearer ${env:SOCIALTOAI_API_KEY}" }
    }
  }
}
```

Already connected over OAuth and want to write a script? Ask your AI to call the `account` tool: its `for_scripts` field says where to create a key and how to send it. No answer ever contains a key.

Every client, step by step: [socialtoai.com/mcp](https://socialtoai.com/mcp/?utm_source=github&utm_medium=repository).

## Straight answers

Prices are from the public price list (price version `pv_7b126258bee4`, updated 2026-12-05, https://socialtoai.com/pricing/?utm_source=github&utm_medium=repository). Dollars are at the $10 pack (3,000 credits). A failed call is not charged; a call that ran and found nothing is.

**Is there an MCP server that lets Claude read Xiaohongshu (RedNote), Douyin and Weibo?**
Yes. One address, `https://mcp.socialtoai.com/mcp`, reads Xiaohongshu (RedNote), Douyin and Weibo in the same connection, along with the other platforms listed above. It reads public content only and needs no account on any of them.

- Xiaohongshu (RedNote) search: 12 credits (about $0.04), 20 a page, about $2.00 per 1,000
- Douyin search: 12 credits (about $0.04), one page a call
- Weibo search: 2 credits (about $0.0067), one page a call
- Douyin comments: 2 credits (about $0.0067), 20 a page, about $0.33 per 1,000
- Weibo comments: 2 credits (about $0.0067), 20 a page, about $0.33 per 1,000

**I don't write code. Can I still read Xiaohongshu and Douyin from an AI app?**
Yes. In the Claude app or ChatGPT, add `https://mcp.socialtoai.com/mcp` as a custom connector (each app's steps are under "Connect" above), sign in to SocialToAI with the code we email you and press Allow, then ask in plain words, for example "What are people on Xiaohongshu saying about camping coffee?". There is no key to copy and nothing to install. Step by step: https://socialtoai.com/mcp/xiaohongshu/?utm_source=github&utm_medium=repository

**How do I export the comments on a Xiaohongshu (RedNote) note?**
Give your AI the note's link and ask it to put the comments in a table. `xiaohongshu.comments`: 12 credits (about $0.04), one page a call; ask for the next page to get more. Replies under a comment come the same way with `reply_of`. Commenters are anonymised.

**Can it turn a Douyin video into a transcript?**
Yes. `douyin.transcript` takes a video's link or share text and returns the whole text, each sentence with its times, and SRT subtitles: 13 credits (about $0.043) for a short video; a long one is charged by its actual minutes, and only when the text is delivered. The same exists for Xiaohongshu (`xiaohongshu.transcript`, 24 credits), Weibo (`weibo.transcript`, 13 credits), Bilibili (`bilibili.transcript`, 14 credits), Kuaishou (`kuaishou.transcript`, 13 credits) and WeChat Channels (`wechat_channels.transcript`, 24 credits).

**Is there one API for several Chinese platforms at once?**
Yes. One account, one MCP address and one HTTPS API (`https://api.socialtoai.com/v1`) reach Xiaohongshu (RedNote), Douyin, Weibo, WeChat Articles, Bilibili, Zhihu, Kuaishou and WeChat Channels, and each action is called the same way on every one that has it. `search` takes a list of platforms in one request (`"platform": ["xiaohongshu", "douyin", "weibo"]`); each platform is one call at its own price.

## Call it from code

Every action is one `POST` to `https://api.socialtoai.com/v1/<action>` with a JSON body:

```bash
curl https://api.socialtoai.com/v1/search \
  -H "Authorization: Bearer $SOCIALTOAI_API_KEY" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "Content-Type: application/json" \
  -d '{"platform": ["reddit", "xiaohongshu"], "query": "air fryer", "since": "2026-10-01"}'
```

`GET /v1/capabilities` and `POST /v1/find` need no key. The OpenAPI document is at [socialtoai.com/openapi.json](https://socialtoai.com/openapi.json), and the whole API for an AI to read at [socialtoai.com/llms.txt](https://socialtoai.com/llms.txt).

## Tools

| Tool | What it does | Billing |
| --- | --- | --- |
| `search` | Search a platform, or several at once; `since`/`until` dates on every platform | credits per call |
| `trending` | A platform's trending list | credits per call |
| `detail` | One post or video by link or id; transcripts where offered | credits per call |
| `comments` | The comments under a post, with likes and reply counts; commenters are anonymised | credits per call |
| `user_profile` | One account: name, bio, verification, followers | credits per call |
| `user_posts` | What one account published | credits per call |
| `find` | Find the right call by what it does, in English or Chinese; asked about docs, it answers the docs links | free |
| `call` | Platform-specific calls beyond the six actions (keyword indexes, creator marketplaces, ad libraries…) | credits per call |
| `capabilities` | Everything callable now, with parameters and prices | free |
| `account` | Balance, daily limits, how to buy, how to get an API key | free |
| `brand_buzz` | What people say about a brand on each platform, with sources | per run, quoted first |
| `comment_insights` | What the comments under your posts are about: topics, questions, purchase intent | per run, quoted first |
| `find_creators` | Creators in a niche on one platform, with size and fit | per run, quoted first |
| `account_watch` | What a set of accounts posted lately and which posts did better than usual | per run, quoted first |
| `creator_card` | One creator across platforms | per run, quoted first |
| `research` | Bulk link data, and viral posts for a topic | per run, quoted first |
| `watch` | Run a search or tool every day or week and deliver only what is new | each run as its calls |
| `watch_news` | What your watches found | free |

Every tool except `watch` is read-only: nothing changes on any platform or in your environment. Each answer states the credits charged and the balance in `billing.display`.

## Pricing

- Credits: $10 = 3,000 · $50 = 20,000 · $200 = 100,000, or any amount from $10 to $2,000. Card or Alipay, priced in USD. No subscription.
- A call costs 1 to 24 credits; most cost 2 (about $0.007). The price of every call is in `capabilities` and on [socialtoai.com/pricing](https://socialtoai.com/pricing/?utm_source=github&utm_medium=repository).
- Tools are priced by scale and quote their price before a costly run; `max_cost_credits` refuses, for free, anything that would cost more.
- Failed calls cost nothing. A search that ran and found nothing is charged.

## Links

- Site: [socialtoai.com](https://socialtoai.com/?utm_source=github&utm_medium=repository)
- Documentation: [socialtoai.com/docs](https://socialtoai.com/docs/?utm_source=github&utm_medium=repository)
- Connect your AI client: [socialtoai.com/mcp](https://socialtoai.com/mcp/?utm_source=github&utm_medium=repository)
- Status: [socialtoai.com/status](https://socialtoai.com/status/?utm_source=github&utm_medium=repository)
- Skill file for your AI: [github.com/socialtoai/socialtoai-skills](https://github.com/socialtoai/socialtoai-skills)
- Support: support@socialtoai.com

Published by the SocialToAI team. Data is content and account information publicly visible on each platform.
