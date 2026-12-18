<!-- modjolt:generated start -->

# atuinsh/atuin: up_arrow_inline = true in atuin's config: the up arrow steps through Atuin…

**Author not named**

A community mod. Not reviewed by ModJolt. Not endorsed by atuin.

up_arrow_inline = true in atuin's config: the up arrow steps through Atuin history on the command line itself, like the shell's own history (prefix = text before the cursor, Down steps back to what you typed), instead of opening the full-screen search; zsh and bash

![A terminal: Atuin history holds git status, docker compose up -d, git commit, ls -la, git push origin main and make test. With up_arrow_inline = true in zsh, typing git and pressing Up fills the comma](evidence/up-inline.png)

_A terminal: Atuin history holds git status, docker compose up -d, git commit, ls -la, git push origin main and make test. With up_arrow_inline = true in zsh, typing git and pressing Up fills the comma (mod content `cac534fb681f`, 2026-12-18)._

## Use

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** There is no link to paste. The request appears when the mod is published. Until then this copy is the mod.

To run it yourself: approve it in your own terminal, then `modjolt use`.

Nothing from the mod runs until you approve it in your own terminal. ModJolt is tested with Node.js 20, 22 and 24.

## Share

Nothing is sent until you approve a publish plan in your own terminal. The repository would be under your GitHub account. The description would not call it an official ModJolt mod.

## Where it runs, and what was checked

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. The checks ran the app on the host. | Code: commit `d57805f70157` (from tag `v18.29.0`), mod content `cac534fb681f`. Environment: macOS 27.3 (Apple silicon), on the host. Checks: up-inline passed, stock-unchanged passed, docs passed. Date: 2026-12-18. ModJolt 0.4.0-rc.6. |
| Linux | Not recorded. | Not recorded. |

ModJolt has not reviewed this mod. The author's own verification is not assumed: ModJolt runs every check again on your machine when you import it.

## What it does and does not do

It changes these files of atuinsh/atuin at commit `d57805f70157` (from tag `v18.29.0`):

- `crates/atuin-client/config.toml`
- `crates/atuin-client/src/settings.rs`
- `crates/atuin/src/command/client/init.rs`
- `crates/atuin/src/command/client/init/bash.rs`
- `crates/atuin/src/command/client/init/zsh.rs`
- `crates/atuin/src/shell/atuin.bash`
- `crates/atuin/src/shell/atuin.zsh`
- `docs/docs/configuration/config.md`
- `docs/docs/configuration/key-binding.md`

| Check | What it shows | Command |
|---|---|---|
| `up-inline` | proof: failed without the mod, passed with it | `python3 "$MODJOLT_CHECKS/inline.py" zsh` |
| `stock-unchanged` | guard: passed with and without the mod | `python3 "$MODJOLT_CHECKS/inline.py" stock` |
| `docs` | proof: failed without the mod, passed with it | `python3 "$MODJOLT_CHECKS/inline.py" docs` |

Flagged by the automatic screen (shown again before you approve):

- build or shell scripts (crates/atuin/src/shell/atuin.bash, crates/atuin/src/shell/atuin.zsh)

It does not touch your existing copies of atuin or their data: your agent fetches a fresh copy. Undo restores code, not data the app stored while the mod ran. A check proves the behaviour it tests, not that the code is safe.

**Safety.** Someone else's code. Its checks, dependency install and build then run in the operating system's sandbox and with no network (the dependency download alone reaches package hosts, pinned by the lock file, and runs nothing; the rest of the install and builds then run sandboxed without network). The app then runs with your own rights.

## Licence

- Upstream: [atuinsh/atuin](https://github.com/atuinsh/atuin), MIT; its licence file: [UPSTREAM-LICENSE](UPSTREAM-LICENSE) (`LICENSE`). The change follows the upstream licence.
- This repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)), unless their creator says otherwise.
- Independent of the atuinsh/atuin project. Licence notices stay if the credit below is removed.

<!-- modjolt:generated end -->

Made with [ModJolt](https://github.com/modjolt/modjolt). This line may be removed. The licence notice stays.
