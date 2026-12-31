# 2password (native Node.js fork)

1Password for coding agents. Your agent finds, uses, and saves secrets without ever seeing them, and asks you to approve far less often.

This fork of [`kitlangton/2password`](https://github.com/kitlangton/2password) runs on **Node.js 26+** (native TypeScript stripping in a checkout and `@effect/platform-node`) instead of Bun.

## Install

Requires [Node.js](https://nodejs.org) 26+ and the [1Password CLI](https://developer.1password.com/docs/cli/get-started/).

```sh
pnpm add -g github:Joabesv/2password   # the CLI (or: npm install -g github:Joabesv/2password)
pnpm dlx skills add Joabesv/2password  # teaches your agent to use it
```

## Use

```sh
2password find openai stripe        # returns op:// references, never values
2password run --env "OPENAI_API_KEY=op://Personal/OpenAI API Key/credential" -- pnpm dev
2password env run .env.tpl -- pnpm dev
2password create api-credential --title "OpenAI API Key" --vault Personal --clipboard
```

Run `2password --help` to see all commands.

## Fewer prompts

- **One prompt per command.** `find` with many queries and env files with many references each need a single 1Password approval.
- **No prompts at all.** Give your agent its own vault and a service account whose token lives in macOS Keychain, on Windows in a file encrypted for your user (DPAPI), or on Linux in your Secret Service keyring (needs `python3-secretstorage`):

  ```sh
  2password service-account setup --vault Automation --create-vault --write --save-vault Personal
  ```

## Safety

- Only `read` and `env resolve` intentionally return or materialize a secret from 2password.
- `run` and `env run` inject plaintext into the selected child process. 2password does not print the value, but the child can; only use them with commands you trust with that credential.
- New secrets come in through the clipboard or a pipe, never as arguments. Every write is read back and checked.
- Writes are never retried automatically.

MIT
