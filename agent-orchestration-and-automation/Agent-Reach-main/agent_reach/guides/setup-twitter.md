# Twitter Advanced Features Configuration Guide (twitter-cli)

Basic Twitter reading is available for free via Jina Reader, without configuration.

Advanced features require twitter-cli (@public-clis/twitter-cli):

- Search tweets (`twitter search`)
- Read full tweets and conversation threads (`twitter tweet`, `twitter thread`)
- User timeline (`twitter timeline`)
- Long-form post reading (`twitter article`)

twitter-cli is a free and open-source tool (installed via pipx), but requires your Twitter account cookie.

## Quick Setup

1. Check if twitter-cli is installed:

```bash
which twitter && echo "installed" || echo "not installed"
```

2. Install twitter-cli:

```bash
pipx install twitter-cli
```

3. Confirm the command is installed (without making authentication requests at this point):

```bash
twitter --help
```

## Obtaining Cookies (Cookie-Editor Method, Recommended)

1. Install the [Cookie-Editor](https://cookie-editor.com/) browser extension
2. Log in to x.com
3. Click the Cookie-Editor icon → Export → Header String
4. Run the configuration command:

```bash
agent-reach configure twitter-cookies "Pasted Header String"
```

This will extract `auth_token` and `ct0`, and safely save them to
`~/.agent-reach/config.yaml`, for `agent-reach doctor` to check if explicit credentials are complete.
`doctor` will not run `twitter status`, will not verify in real time whether the account is valid, and will not modify the current Shell.

By default, only `~/.agent-reach/config.yaml` is written. Only when the user explicitly agrees to duplicate credentials and explicitly adds
`--sync-legacy-twitter` will it additionally write to:

- `~/.config/xfetch/session.json`
- `~/.config/bird/credentials.env`

```bash
agent-reach configure twitter-cookies "Pasted Header String" --sync-legacy-twitter
```

`agent-reach uninstall` will only remind you of these legacy copies and will not automatically delete them. When cleaning up,
ask the user for confirmation first, then manually delete the two files above.

`twitter` is an independent upstream command and does not read Agent Reach's configuration file. When directly running
`twitter status/search/read/...`, you must explicitly set `TWITTER_AUTH_TOKEN` and `TWITTER_CT0` in the current Shell or child process environment
as described in the next section. Do not rely on automated reading of browser cookies.

## Setting Cookies Manually

If you already know `auth_token` and `ct0`:

1. Install twitter-cli (if not installed): `pipx install twitter-cli`

2. Set environment variables:

```bash
export TWITTER_AUTH_TOKEN="your_auth_token"
export TWITTER_CT0="your_ct0"
```

3. Test:

```bash
twitter search "test" -n 1
```

## Proxy Configuration

> twitter-cli supports setting proxies via environment variables:

```bash
export HTTP_PROXY="http://user:pass@host:port"
export HTTPS_PROXY="http://user:pass@host:port"
twitter search "test" -n 1
```

Or using global proxy tools:

```bash
proxychains twitter search "test" -n 1
```

## Fallback: bird CLI

If you have already installed [bird CLI](https://www.npmjs.com/package/@steipete/bird) (`npm install -g @steipete/bird`), it will also work properly. Agent Reach will automatically detect and use an installed bird CLI. Both have similar functionality; twitter-cli is the currently recommended solution.
