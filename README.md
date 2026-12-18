# Atuin, with an inline up arrow

<!-- modjolt:generated start -->
<img src="images/modjolt-mark.png" alt="ModJolt" width="160">

**Official [ModJolt](https://github.com/modjolt/modjolt) mod.** ModJolt: you describe the feature you want in an app, Claude Code builds it, and ModJolt keeps it working when the app updates. Not endorsed by Atuin's maintainers.

![A terminal: Atuin history holds git status, docker compose up -d, git commit, ls -la, git push origin main and make test. With up_arrow_inline = true in zsh, typing git and pressing Up fills the command line with git push origin main, then git commit, then git status; Down steps back to git push and then to the typed git. No full-screen search opens.](images/up-inline.png)

Keep Atuin's synced history and get the up arrow you are used to: with `up_arrow_inline = true`, Up fills the command line with the previous command, one at a time, the way zsh and bash do on their own, instead of opening the full-screen search. Type the start of a command first and Up only steps through commands that start with it; Down steps back, and past the newest match it gives back what you typed. Ctrl-r still opens Atuin's search. For [Atuin](https://github.com/atuinsh/atuin) 18.29.0, zsh and bash.

**Get it.** A drop-in `atuin` 18.29.0 binary with this mod. On Linux x64:

```bash
curl -fsSL https://github.com/modjolt/atuin-up-inline/releases/download/v1/atuin-up-inline_linux_amd64.tar.gz | tar xz && ./atuin/atuin --version
```

Put `atuin/atuin` where your current `atuin` is, add `up_arrow_inline = true` to `~/.config/atuin/config.toml` and open a new shell. [All downloads](https://github.com/modjolt/atuin-up-inline/releases/latest): Linux x64 and ARM64, macOS Apple silicon and Intel.

**Asked for in** [atuin #798](https://github.com/atuinsh/atuin/issues/798).

## Install

**Runs on macOS.** Not tried on Linux yet. Builds Atuin with Cargo (Rust 1.95 or newer).

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** Paste:

```text
Give me atuinsh/atuin with this exact mod: https://github.com/modjolt/atuin-up-inline/tree/8b16f4bc89308acabb821aad5f20694080b1fa7d/up-inline and nothing else. Use ModJolt from its Claude Code plugin; if ModJolt is not installed, stop and ask me to run /plugin install modjolt --marketplace modjolt/modjolt first. Use a fresh copy of the Atuin version the mod names. Before the import, run modjolt config install "cargo fetch" and modjolt config build 'cargo build --offline --locked --bin atuin --target-dir "$MODJOLT_BUILD/target" && cp "$MODJOLT_BUILD/target/debug/atuin" "$MODJOLT_BUILD/atuin"' in that copy. The build folder needs tens of GB of free disk. Show me what the mod changes and stop for my own approval before any third-party code runs. Then open the working app.
```

Nothing from the mod runs until you approve it in your own terminal. The link is pinned to commit `8b16f4bc89308acabb821aad5f20694080b1fa7d`.

## What it does and does not do

Atuin gets one setting, `up_arrow_inline` (default `false`).

- With it on, `atuin init zsh` and `atuin init bash` bind Up and Down (and `k`/`j` in vi command mode) to inline history instead of the search UI.
- Each press asks Atuin for the next match (`atuin search --search-mode prefix --cmd-only`), so commands from your other shells and machines show up, not a list loaded when the shell started.
- The prefix is the text before the cursor when you first press Up. Editing the line starts a new search.
- It follows `filter_mode_shell_up_key_binding` if you set it, for example `directory` to step only through commands run in this folder.
- In zsh, Up inside a multi-line command moves between its lines first.
- Documented in the configuration reference and the sample `config.toml`.

Limits: zsh and bash (4 or newer, or ble.sh) only; with older bash, fish, Nushell, xonsh and PowerShell, Up still opens the search UI. Each press runs `atuin search` once, which is quick but not instant on a very large history. It builds on the scripts people shared in the request thread ([Nezteb](https://gist.github.com/Nezteb/81e8f6b78036894a28a4a40772bdda54), [tyalie](https://gist.github.com/tyalie/7e13cfe2ec62d99fa341a07ed12ef7c0), [alextremblay](https://gist.github.com/alextremblay/316d2beede9acd1a29d45d9d32dd310f)) and on the design a maintainer suggested there: the same behaviour, built into Atuin behind a config option.

**Create.** Ask Claude to extend this mod and keep these checks. That stays on your machine until you share it.

**Share.** A mod you publish is a community mod under your name. It is not an official ModJolt mod.

## Checks and the tested code

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. | 2026-12-18, on a Mac. Code: Atuin v18.29.0, mod tree `8b16f4bc89308acabb821aad5f20694080b1fa7d`. Evidence: `up-inline/images/up-inline.png` in that tree. Checks: `up-inline`, `docs` and `stock-unchanged`. |
| Linux | The app can run on Linux. | Not recorded. |

No Node.js requirement. Builds Atuin with Cargo (Rust 1.95 or newer). The checks need Python 3.8 or newer and zsh; the bash check needs bash 4 or newer.

## Licence

Independent mod, not endorsed by Atuin's maintainers; the code change follows Atuin's MIT licence ([UPSTREAM-LICENSE](up-inline/UPSTREAM-LICENSE)); this repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)).

Made with [ModJolt](https://github.com/modjolt/modjolt). Make the feature. Keep the change. Share the feature, not the fork.
<!-- modjolt:generated end -->
