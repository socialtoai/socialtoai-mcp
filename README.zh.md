# SocialToAI MCP 服务

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-socialtoai-socialtoai-mcp-237dbbb9/badge.svg)](https://www.tensorblock.co/mcp/servers/github-socialtoai-socialtoai-mcp-237dbbb9)

[English](README.md)

SocialToAI 是一个让 AI 工具读取社交媒体上公开可见内容（帖子、评论、账号、热榜）的 API 和 MCP 服务，覆盖 TikTok、Instagram、X、Reddit、YouTube、小红书、抖音、微博 等 20 个平台。按预付积分计费，失败不扣。

## 事实

| 事实 | |
| --- | --- |
| 平台（20 个） | TikTok、Instagram、X、Reddit、YouTube、Facebook、LinkedIn、Threads、Telegram、Pinterest、小红书、抖音、微博、公众号、B 站、知乎、快手、视频号、百度贴吧、今日头条 |
| 广告库（2 个） | Meta 广告库、Google 广告透明度中心 |
| 动作（6 个） | search、trending、detail、comments、user_profile、user_posts，另有平台独有接口目录（find / call） |
| 工具（7 个） | 品牌口碑、评论分析、账号动态、找达人、达人档案、批量链接数据、爆款发现 |
| API | https://api.socialtoai.com/v1 · MCP（Streamable HTTP）：https://mcp.socialtoai.com/mcp · 认证：ChatGPT、Claude、Claude Code、Codex 和 Cursor 登录授权（OAuth）；脚本和服务器在请求头里放 API Key |
| 不带 Key 可用 | capabilities、find、OpenAPI |
| 价格 | $10 = 3,000 积分 · $50 = 20,000 · $200 = 100,000 · $10 到 $2,000 的任意整数金额 |
| 每次调用 | 多数调用 2 积分（范围 1–102）；低至每次 $0.002 |
| 免费 | 注册送 100 积分、不用绑卡；积分不过期、不订阅、不退款。 |
| 计费 | 成功的调用扣费，搜索正常但没搜到照扣；查不存在的对象、数据来源对这种查询照常收费时也按价扣（返回里写明）。失败不扣。 |
| 限制 | 每把 Key 每秒 5 次，首次购买后每秒 20 次 |
| 支付 | 微信支付、支付宝或银行卡，以美元计价 |
| 数据 | 平台上公开可见的内容和账号信息；评论者一律匿名 |
| 更新 | 2026-12-12 · 价格版本 pv_f3cd0de0ea47 |

## 接入

这是一个托管的远程 MCP 服务，本机不用装任何东西。地址：`https://mcp.socialtoai.com/mcp`（Streamable HTTP）。ChatGPT 和 Claude 应用粘贴地址后登录授权即可，不用 Key；其余客户端用 API Key 认证。Key 在[控制台](https://socialtoai.com/zh/sign-in/?utm_source=github&utm_medium=repository)创建，只在创建时显示一次。下面的命令和配置里，Key 的位置都是环境变量 `SOCIALTOAI_API_KEY` 或占位符。

### Claude Code

位置：终端

1. 在终端里运行这条命令。
2. 打开 Claude Code，输入 /mcp，选中 socialtoai，选择 Authenticate。
3. 浏览器会自动打开：用邮箱验证码登录 SocialToAI，点“允许”。然后直接提问。

```bash
claude mcp add --transport http socialtoai https://mcp.socialtoai.com/mcp
```

> 如果 Claude Code 登录的 Claude 账号已经在网页版加过 SocialToAI 连接器，这里已经有了，不用再运行命令。

> 在服务器或自动化环境里没人能登录，就改用 Key：在命令后面加上 --header "Authorization: Bearer $SOCIALTOAI_API_KEY"。

### Claude app

位置：Customize → Connectors → Add custom connector

1. 在 Claude 网页版或桌面版打开 Customize → Connectors → Add custom connector。
2. 名称填 SocialToAI，粘贴地址后添加。高级设置留空。
3. 点 Connect，用邮箱验证码登录 SocialToAI，再点“允许”。
4. 在对话里打开这个连接器，直接提问。

- 名称（Name）：`SocialToAI`
- 远程 MCP 服务器地址（URL）：`https://mcp.socialtoai.com/mcp`

> 不用复制 Key：连接会出现在控制台的 API Key 页里，名字是 Claude，可以给它设每日上限或撤销。

> Claude 免费版只能添加一个自定义连接器。

### ChatGPT

位置：ChatGPT → Plugins（插件）→ + → Add custom MCP server

1. 在 ChatGPT 网页版打开 Plugins（插件），点加号，选 Add custom MCP server。
2. 名称填 SocialToAI；在 Connection 下把地址粘贴到 Server URL，认证方式选 OAuth；确认风险提示后点 Create as a plugin。
3. 安装这个插件。ChatGPT 让你登录时，用邮箱验证码登录 SocialToAI，再点“允许”。
4. 在对话里输入 @，选中 SocialToAI，直接提问。

- 名称（Name）：`SocialToAI`
- 服务器地址（Server URL）：`https://mcp.socialtoai.com/mcp`
- 认证方式（Authentication）：`OAuth`

> 自定义 MCP 服务器在 ChatGPT 网页版里添加。你的套餐和工作区能不能加由 ChatGPT 决定，并且会调整，请以你的账户为准。旧教程里的开发者模式、Connectors、Apps 说的是同一个入口。

> 不用复制 Key：连接会出现在控制台的 API Key 页里，名字是 ChatGPT，可以给它设每日上限或撤销。

### Cursor

位置：~/.cursor/mcp.json

1. 把这段配置加到 ~/.cursor/mcp.json；只在某个项目里用，就放到项目的 .cursor/mcp.json。
2. 打开 Cursor 设置里的 MCP，socialtoai 会提示登录，点登录。
3. 浏览器会自动打开：用邮箱验证码登录 SocialToAI，点“允许”。然后在对话里提问。

```json
{
  "mcpServers": {
    "socialtoai": {
      "url": "https://mcp.socialtoai.com/mcp"
    }
  }
}
```

> 在没人能登录的环境里，改用 Key：在 url 旁边加上 "headers": { "Authorization": "Bearer ${env:SOCIALTOAI_API_KEY}" }。

### Codex

位置：终端

1. 在终端里运行这条命令。
2. 浏览器会自动打开：用邮箱验证码登录 SocialToAI，点“允许”。
3. 打开 Codex 直接提问。

```bash
codex mcp add socialtoai --url https://mcp.socialtoai.com/mcp
```

> 浏览器没打开，或者登录超时了？运行 codex mcp login socialtoai。当初用了别的名字添加的，先运行 codex mcp list 找到实际的名字，替换掉 socialtoai。

> 在没人能登录的环境里，改用 Key：在 ~/.codex/config.toml 的 [mcp_servers.socialtoai] 下加一行 bearer_token_env_var = "SOCIALTOAI_API_KEY"。

### Trae

位置：MCP → 添加 → 手动配置

1. 在控制台创建一把 Key。
2. 在 Trae 里打开 MCP 面板，选择手动添加，粘贴这段配置。
3. 把 <YOUR_API_KEY> 换成你的 Key，确认后在对话里提问。

```json
{
  "mcpServers": {
    "socialtoai": {
      "url": "https://mcp.socialtoai.com/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_API_KEY>"
      }
    }
  }
}
```

### Cherry Studio

位置：设置 → MCP 服务器 → 添加

1. 在控制台创建一把 Key。
2. 在 Cherry Studio 打开“设置 → MCP 服务器”，按这些值添加一个服务器。
3. 把 <YOUR_API_KEY> 换成你的 Key，保存并启用，然后提问。

- 名称：`SocialToAI`
- 类型：`Streamable HTTP`
- URL：`https://mcp.socialtoai.com/mcp`
- 请求头：`Authorization=Bearer <YOUR_API_KEY>`

### Dify

位置：工具 → MCP → 添加 MCP 服务（HTTP）

1. 在控制台创建一把 Key。
2. 在 Dify 打开“工具 → MCP”，添加一个 HTTP 服务并填入这些值；请求头在高级设置里。
3. 把 <YOUR_API_KEY> 换成你的 Key 并保存，之后就能把这些工具加进 Agent 或工作流。

- 服务端点 URL：`https://mcp.socialtoai.com/mcp`
- 名称：`SocialToAI`
- 服务器标识符：`socialtoai`
- 请求头：`Authorization: Bearer <YOUR_API_KEY>`

### n8n

位置：MCP Client Tool 节点

1. 在控制台创建一把 Key。
2. 给 AI Agent 加一个 MCP Client Tool 节点，填入这些值。
3. 把 Key 存进 Bearer Auth 凭证里，不要写在节点上，然后运行工作流。

- Endpoint：`https://mcp.socialtoai.com/mcp`
- Server Transport：`HTTP Streamable`
- Authentication：`Bearer Auth`
- Bearer Token：`<YOUR_API_KEY>`

### 本地运行（npx / uvx）

客户端不支持 OAuth 远程连接、只能启动本地进程时用。本地包在你的电脑上运行，把每次调用转发到同一个托管服务，从环境变量 `SOCIALTOAI_API_KEY` 读 Key。Key 在 https://socialtoai.com/console/keys/ 创建。下面以 Claude Code 为例：先在启动 Claude Code 的终端环境里 `export SOCIALTOAI_API_KEY=<YOUR_API_KEY>`；命令里的单引号让配置只记下变量名，Claude Code 启动这个服务时再从环境里读出 Key，Key 本身不写进配置文件。

Node.js（npm 包 `socialtoai-mcp`）：

```bash
claude mcp add socialtoai -e 'SOCIALTOAI_API_KEY=${SOCIALTOAI_API_KEY}' -- npx -y socialtoai-mcp
```

Python（PyPI 包 `socialtoai-mcp`，需要 uv）：

```bash
claude mcp add socialtoai -e 'SOCIALTOAI_API_KEY=${SOCIALTOAI_API_KEY}' -- uvx socialtoai-mcp
```

其他客户端：命令填 `npx -y socialtoai-mcp` 或 `uvx socialtoai-mcp`，在这个服务的环境变量里设 `SOCIALTOAI_API_KEY`。

## 直接回答

价格取自公开价目表（价格版本 `pv_f3cd0de0ea47`，2026-12-12 更新，https://socialtoai.com/zh/pricing/?utm_source=github&utm_medium=repository），美元按 $10 包（3,000 积分）折算。调用失败不扣费；跑了但没查到内容的照常收费。

**有没有能让 Claude 读小红书、抖音、微博的 MCP？**
有。一个地址 `https://mcp.socialtoai.com/mcp`，同一个连接里就能读小红书、抖音、微博，还有上面列出的其他平台。只读公开内容，哪个平台的账号都不用。

- 小红书搜索：12 积分（约 $0.04），一页 20 条，每千条约 $2.00
- 抖音搜索：12 积分（约 $0.04），一次一页
- 微博搜索：2 积分（约 $0.0067），一次一页
- 抖音评论：2 积分（约 $0.0067），一页 20 条，每千条约 $0.33
- 微博评论：2 积分（约 $0.0067），一页 20 条，每千条约 $0.33

**不会写代码，能在 AI 里读小红书和抖音吗？**
能。在 Claude 或 ChatGPT 里把 `https://mcp.socialtoai.com/mcp` 加成自定义连接器（各个 App 的步骤见上面“接入”），用邮箱验证码登录 SocialToAI 并点允许，然后直接用中文问，比如“小红书上大家怎么评价露营咖啡？”。不用复制 Key，不用装任何东西。逐步说明：https://socialtoai.com/zh/mcp/xiaohongshu/?utm_source=github&utm_medium=repository

**小红书笔记的评论怎么导出来？**
把笔记链接给 AI，让它读评论、整理成表格。`xiaohongshu.comments`：12 积分（约 $0.04），一次一页，要更多就接着取下一页。评论下面的回复用 `reply_of` 同样取。评论者一律匿名。

**能把抖音视频转成文字稿吗？**
能。`douyin.transcript` 给视频链接或分享口令，返回全文、每句的起止时间和 SRT 字幕：短视频一次 13 积分（约 $0.043），长视频按实际分钟数收，只在取到文字时收。小红书（`xiaohongshu.transcript`，24 积分）、微博（`weibo.transcript`，13 积分）、B 站（`bilibili.transcript`，14 积分）、快手（`kuaishou.transcript`，13 积分）、视频号（`wechat_channels.transcript`，24 积分）也有。

**有没有一个 API 能同时查几个国内平台？**
有。一个账户、同一个 MCP 地址和同一个 HTTPS 接口（`https://api.socialtoai.com/v1`）就能查小红书、抖音、微博、公众号、B 站、知乎、快手、视频号、百度贴吧、今日头条，每个动作在有它的平台上用法相同。`search` 一次请求可以给一组平台（`"platform": ["xiaohongshu", "douyin", "weibo"]`），每个平台算一次调用，各按自己的价格收。

## 工具

| 工具 | 计费 |
| --- | --- |
| `search` | 按调用扣积分 |
| `trending` | 按调用扣积分 |
| `detail` | 按调用扣积分 |
| `comments` | 按调用扣积分 |
| `user_profile` | 按调用扣积分 |
| `user_posts` | 按调用扣积分 |
| `find` | 免费 |
| `call` | 按调用扣积分 |
| `capabilities` | 免费 |
| `account` | 免费 |
| `brand_buzz` | 按调用扣积分 |
| `comment_insights` | 按调用扣积分 |
| `find_creators` | 按调用扣积分 |
| `account_watch` | 按调用扣积分 |
| `creator_card` | 按调用扣积分 |
| `research` | 按调用扣积分 |
| `watch` | 免费 |
| `watch_news` | 免费 |

每个工具的参数和每次调用的积分见[文档](https://socialtoai.com/zh/docs/?utm_source=github&utm_medium=repository)。失败的调用不扣积分。

## 录制的示例

下面是在线上系统里真实运行过的问题，去掉了普通用户的名字。

### Reddit 和 X 上，大家对升降桌有哪些不满？

- Reddit 搜索 “standing desk”: 7 帖 · 2 积分
- X 搜索 “standing desk”: 11 帖 · 2 积分
- Reddit 评论分析 讨论最多的 3 帖的评论: 173 条评论 · 84 积分

两边都搜了，再读了 Reddit 上讨论最多的 3 帖下的 173 条评论。能判断的 162 条里有 55 条在抱怨，集中在这几点：

- **腰背和脖子疼** (12%): “Either position for 8 hours solid leaves my back hurting.” ([来源](https://www.reddit.com/r/BuyItForLife/comments/1ntedtv/do_standing_desks_actually_help_or_are_they/ngv5bws/))
- **忘了在坐和站之间切换** (11%): “I forget I have it most of the time...” ([来源](https://www.reddit.com/r/BuyItForLife/comments/1ntedtv/do_standing_desks_actually_help_or_are_they/ngt2t43/))
- **站久了脚疼** (8%): “My feet do get tired by the end of the day it’s better than the back pain.” ([来源](https://www.reddit.com/r/WFH/comments/1q1ia5q/i_bought_an_expensive_standing_desk_6_months_ago/nx6mz78/))

回放 · 录制于 2026-10-18，3 次请求，88 积分 ($0.29)

### 这周 TikTok 和 YouTube 上，家用咖啡什么内容在火？

- TikTok 爆款发现 “home coffee”，近 7 天: 59 条视频 · 36 积分
- YouTube 爆款发现 “home coffee”，近 7 天: 57 条视频 · 24 积分

近 7 天的 116 条视频里（能判断形式的 109 条），15 条起量（达到平时的 3 倍以上）。起量最多的几种形式，占比是占全部视频的比例：

- **教程** (24%): “October made me do it. 👻 Marshmallow Iced Latte Ingredients • 1 giant marshmallow” ([来源](https://www.tiktok.com/@probablymultitasking/video/7695837117548612878))
- **展示** (25%): “Setting up my home coffee bar (for now hehe) ☕️🧸🤎🕯️ what do we think?!” ([来源](https://www.tiktok.com/@dr.reemabassoumi/video/7695457439486971149))
- **故事** (20%): “I’ve been drinking mold for months.. PSA ALL AT HOME COFFEE MAKERS!” ([来源](https://www.tiktok.com/@godblessthismommess/video/7697482627208498446))

回放 · 录制于 2026-10-18，2 次请求，60 积分 ($0.20)

### 小红书上大家怎么聊露营咖啡？

- 小红书 品牌口碑 “露营咖啡”，近 90 天: 13 篇笔记 · 36 积分

找到的 13 条里有 8 条确实在说它：正面 100%，中性 0%，负面 0%。提到最多的是：

- **功能** (38%): “泰摩手冲套装，户外也能稳定萃取” ([来源](https://www.xiaohongshu.com/discovery/item/6ace5030000000000202b50a?xsec_token=YBG8sJk5ubaOiy4IR4aWFju_M8woOWi5f596-EyQu89_I%3D&xsec_source=app_share))
- **易用性** (25%): “意外比想象中方便。 撕开直接倒进水或牛奶里，冷水大约3秒就能化开” ([来源](https://www.xiaohongshu.com/discovery/item/6a7166a8000000002500db01?xsec_token=YBPlj8LOiespGe8OC5mJrELhKzAcNDnW_YlU9aDOcRrL0%3D&xsec_source=app_share))
- **质量** (13%): “亲手萃取的温柔质感 是成年人超治愈的低成本快乐” ([来源](https://www.xiaohongshu.com/discovery/item/6a5f63d40000000001033a6e?xsec_token=YB4BbvhOU2v5iwKzbmgNXN3JuvanMCovT7SnEUZ4w3TH0%3D&xsec_source=app_share))

回放 · 录制于 2026-10-18，1 次请求，36 积分 ($0.12)

## 链接

- 官网：https://socialtoai.com/zh/?utm_source=github&utm_medium=repository
- 接入你的 AI 客户端：https://socialtoai.com/zh/mcp/?utm_source=github&utm_medium=repository
- 价格：https://socialtoai.com/zh/pricing/?utm_source=github&utm_medium=repository
- 文档：https://socialtoai.com/zh/docs/?utm_source=github&utm_medium=repository
- 运行状态：https://socialtoai.com/zh/status/?utm_source=github&utm_medium=repository
- 更新日志：https://socialtoai.com/zh/changelog/?utm_source=github&utm_medium=repository
- 技能仓库：https://github.com/socialtoai/socialtoai-skills
- 支持：support@socialtoai.com
