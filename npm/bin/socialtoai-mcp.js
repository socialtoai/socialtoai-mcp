#!/usr/bin/env node
// Local stdio MCP server for SocialToAI.
// It relays every MCP message between your client (stdin/stdout) and the hosted
// server at https://mcp.socialtoai.com/mcp, adding your API key to each request.
// Logs go to stderr only; stdout carries MCP messages.
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { StreamableHTTPClientTransport } from '@modelcontextprotocol/sdk/client/streamableHttp.js';

const VERSION = '0.1.0';
const url = new URL(process.env.SOCIALTOAI_MCP_URL || 'https://mcp.socialtoai.com/mcp');
const key = (process.env.SOCIALTOAI_API_KEY || '').trim();

const log = (...parts) => console.error('[socialtoai-mcp]', ...parts);

if (process.argv.includes('--version') || process.argv.includes('-v')) {
  console.log(VERSION);
  process.exit(0);
}
if (process.argv.includes('--help') || process.argv.includes('-h')) {
  console.log(`socialtoai-mcp ${VERSION}

Runs SocialToAI as a local (stdio) MCP server.

  SOCIALTOAI_API_KEY   required. Create one at https://socialtoai.com/console/keys/
                       (new accounts get 100 free credits, no card).

Example (Claude Code):
  claude mcp add socialtoai -e SOCIALTOAI_API_KEY=stai_live_... -- npx -y socialtoai-mcp

A client that can sign in with OAuth (Claude, ChatGPT, Codex, Cursor) can skip this
package and connect to https://mcp.socialtoai.com/mcp directly.`);
  process.exit(0);
}
if (!key) {
  log('SOCIALTOAI_API_KEY is not set. Create a key at https://socialtoai.com/console/keys/ and pass it in the environment.');
}

const local = new StdioServerTransport();
const remote = new StreamableHTTPClientTransport(url, {
  requestInit: {
    headers: {
      ...(key ? { Authorization: `Bearer ${key}` } : {}),
      'User-Agent': `socialtoai-mcp/${VERSION} (stdio)`,
    },
  },
});

const pending = new Map(); // request id -> method, to read the negotiated protocol version
let closing = false;

async function shutdown(code = 0) {
  if (closing) return;
  closing = true;
  await Promise.allSettled([remote.close(), local.close()]);
  process.exit(code);
}

function errorReply(id, err) {
  const text = String(err?.message || err);
  const unauthorized = err?.code === 401 || /"code":"unauthorized"/.test(text);
  return {
    jsonrpc: '2.0',
    id,
    error: {
      code: -32001,
      message: unauthorized
        ? 'SocialToAI rejected the API key (missing, mistyped or revoked). Set SOCIALTOAI_API_KEY to a key from https://socialtoai.com/console/keys/. Nothing was charged.'
        : `SocialToAI request failed: ${text}`,
    },
  };
}

local.onmessage = async (message) => {
  if ('method' in message && 'id' in message) pending.set(message.id, message.method);
  try {
    await remote.send(message);
  } catch (err) {
    if ('method' in message && 'id' in message) {
      pending.delete(message.id);
      await local.send(errorReply(message.id, err));
    }
  }
};

remote.onmessage = async (message) => {
  if ('id' in message && !('method' in message) && pending.has(message.id)) {
    const method = pending.get(message.id);
    pending.delete(message.id);
    if (method === 'initialize' && message.result?.protocolVersion) {
      remote.setProtocolVersion?.(message.result.protocolVersion);
    }
  }
  await local.send(message);
};

remote.onerror = (err) => log(String(err?.message || err));
local.onerror = (err) => log(String(err?.message || err));
local.onclose = () => shutdown(0);
process.stdin.on('end', () => shutdown(0));
process.on('SIGINT', () => shutdown(0));
process.on('SIGTERM', () => shutdown(0));

await remote.start();
await local.start();
