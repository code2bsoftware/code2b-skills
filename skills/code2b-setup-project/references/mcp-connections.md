# Own Linear, Slack and CodeRabbit MCP connections

Every developer connects Linear MCP and Slack MCP in Claude Code under their own account. Only such a connection verifies a lead or a company rule owner (SKILL.md, "Lead identity", "Own connection only"). The guided steps are in SKILL.md, Step 5 ("Configure MCP connections locally").

This file holds no secret. The Slack Client Secret comes only from Alex or Dusan (the company rule owners). Never paste it into a chat.

## Linear

1. Add the server:

   ```bash
   claude mcp add --scope user --transport http linear https://mcp.linear.app/mcp
   ```

2. Sign in through `/mcp` or the server's `authenticate` tool, with the developer's own Linear account.

Linear's MCP server supports OAuth with dynamic client registration: no app is needed.

## Slack

1. The developer runs the command with the `!` prefix, so the Client Secret is typed into the command's own prompt and never reaches the chat:

   ```bash
   claude mcp add --scope user --transport http slack https://mcp.slack.com/mcp --client-id 12389359179845.12921163128546 --client-secret --callback-port 3118
   ```

2. When prompted, enter the **Client Secret**, not the Signing Secret. A wrong value fails with `bad_client_secret`.
3. Sign in through `/mcp` or the server's `authenticate` tool, with the developer's own Slack account.

Slack connects through the internal Slack app "Code2b Claude Code" in the Code2b Slack workspace. Only this one workspace is supported.

## CodeRabbit

Optional, and read-only for this workflow. This connection never verifies a lead.

1. Add the server:

   ```bash
   claude mcp add --transport http --scope user coderabbit https://mcp.coderabbit.ai/
   ```

2. Sign in through `/mcp` with the developer's own CodeRabbit account, the one linked to their GitHub account. Nobody signs in with another person's account.
3. Choose the organization that owns the repository. A connection works for one organization only.
4. Choose **Read only** when the consent page offers it. Otherwise the connection can also write; the workflow still uses only read tools.

A connection lasts at most 30 days; then sign in again. All connections of an organization share its CodeRabbit API limit.

**Verify:** the connection status shows the right organization, and the repository is in the result of `list_repositories`. An empty review status (`review: null`) is not an error.

## Precedence

A server added in Claude Code takes precedence over a claude.ai connector with the same URL. Nothing needs to be disabled.

## Restart

Tools of a server added during a session may appear only after `/exit` and `claude --continue`.

## Verify

- **Linear:** `whoami`.
- **Slack:** `slack_read_user_profile` without a user ID.

The result must name the developer.

## Recreating the Slack app (company rule owners only)

The app ID is `A0CT34T3SG2` in the Code2b workspace (`code2bhq`, team `T0CBFAK59QV`).

1. Create the app from this manifest:

   ```json
   {
     "display_information": { "name": "Code2b Claude Code" },
     "oauth_config": {
       "redirect_urls": ["http://localhost:3118/callback"],
       "scopes": {
         "user": ["chat:write", "search:read.public", "channels:history", "users:read", "canvases:read"]
       }
     },
     "settings": {
       "org_deploy_enabled": false,
       "socket_mode_enabled": false,
       "token_rotation_enabled": false
     }
   }
   ```

2. Enable Slack MCP server access in the app settings. Without that switch the server answers HTTP 400 "App is not enabled for Slack MCP server access".

The Slack CLI and Bolt templates are not needed.

## Scopes

Claude Code requests every scope the Slack MCP server advertises, not only the manifest's. Slack accepted this in the DEV-1120 test.
