# Contributing to LUNA

Thanks for taking the time. This file is the bar for changes that land in this repository. Pull requests that ignore it may be closed without merge.

## Before you write code

Open or claim an issue before any non-trivial pull request. Comment on the issue so it is clear you are working on it. A trivial fix (a typo, a broken link, a one-line comment) does not need an issue. A behaviour change, a new plugin, a new dependency, or a refactor does.

One focused change per pull request. Do not mix a bug fix, a feature, and a drive-by reformat.

## Branches and commits

Branch from `main`:

```text
<type>/<short-description>
```

Use the same type as the commit: `feat`, `fix`, `docs`, `refactor`, `test`, `perf`, `ci`, `chore`. Example: `fix/wayland-limit-log`.

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):

```text
type(scope): short imperative summary
```

The scope is optional. The summary is lowercase, has no trailing period, and says what the change does. Use the body to say why, when the subject is not enough. Types:

| Type | Use for |
|---|---|
| `feat` | A user-visible capability |
| `fix` | A defect |
| `docs` | Documentation only |
| `refactor` | Behaviour-preserving restructure |
| `test` | Tests only |
| `perf` | A measured performance change |
| `ci` | GitHub Actions or other automation |
| `chore` | Tooling or repo hygiene that is none of the above |

## Check locally

There is no packaging build and no configured linter. Do not add one in the same pull request as a feature. The commands that exist are:

```bash
python3 -m pip install -r requirements.txt
python3 -m compileall -q .
QT_QPA_PLATFORM=offscreen python3 -m providers._tests
```

`compileall` is the syntax check. `python -m providers._tests` is the automated test. It needs no API key and no network; the settings-panel cases need `QT_QPA_PLATFORM=offscreen` when there is no display. On Windows, `set QT_QPA_PLATFORM=offscreen` before the same Python command, or use `py -3.11`.

`python3 setup.py` is the install path for a machine that will run the assistant. It also downloads Playwright browsers. The self-test does not need those browsers.

If you cannot run the GUI test, say so in the pull request and paste the command output. Do not claim it passed.

## Dependencies

Do not add a package to `requirements.txt` without an issue that says why the standard library and the current dependencies are not enough. Optional heavy packages stay in the commented section of that file. A plugin that needs a library must import it inside `try` / `except` at the point of use, the way the existing plugins do, so a missing extra disables that plugin only.

## Secrets and personal data

Do not commit credentials, tokens, session files, or personal data. That includes:

- `config/api_keys.json` and anything under `config/certs/` or `config/whatsapp_web/`
- Google OAuth files (`token*.json`, `client_secret*.json`)
- `memory/long_term.json` and other runtime memory the app writes
- `.env` files

If a change needs a key, document the key **name** in the pull request. Never the value. Scrub logs before you paste them into an issue.

## Generated code

You may use an assistant to draft a change. You may not open a pull request full of code you have not read. Bulk dumps, unexplained rewrites, and files that do not match the style of the surrounding code will be closed. The in-repo coding agent reads `AGENTS.md` for a reason: generated code that looks valid and does nothing has already landed here once.

## Code that has to stay true

Read `AGENTS.md` before you touch `actions/`, `plugins/`, or `gui/`. The short version:

- The voice session and tools run off the Qt thread. Code in `actions/` and `plugins/` must not create or touch a Qt widget.
- To show something, call the thread-safe methods on `player` (`write_log`, `show_content`, `show_quiz`, `show_review`, `show_video`). `player` may be `None`.
- A plugin is `plugins/<name>.py` with a `PLUGIN` dict and `run(parameters, player=None, session_memory=None) -> str`. Return a short sentence. Do not raise. Return quickly; put slow work on a thread.
- Model calls go through `core.gemini`, and every call can return `None`.
- Do not write `config/api_keys.json` yourself. Use `memory/config_manager.py`.
- Colours come from `gui/theme.py`. Fonts come from `gui/style.py`.

`plugins/_template.py` is the copy-and-fill starting point.

## Review

Every pull request needs a review from a maintainer before it is merged. `@Jithin-J-Nair` is the code owner (`.github/CODEOWNERS`). Approval is the maintainer's decision, including for pull requests opened by the maintainer when someone else is available to review. Do not merge your own unreviewed change.

Maintainers may close, without merging, a pull request that skips the issue, bundles unrelated changes, fails the local checks, adds a dependency without discussion, includes secrets or personal data, or is an unreviewed generated dump.
