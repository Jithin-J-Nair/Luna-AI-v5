# LUNA

A desktop voice assistant that listens, speaks, and carries out work on the computer in front of you.

This repository is the current version of LUNA and supersedes [Luna-AI](https://github.com/Jithin-J-Nair/Luna-AI).

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![PyQt6](https://img.shields.io/badge/UI-PyQt6-green)](https://www.riverbankcomputing.com/software/pyqt/)
[![CI](https://github.com/Jithin-J-Nair/Luna-AI-v5/actions/workflows/ci.yml/badge.svg)](https://github.com/Jithin-J-Nair/Luna-AI-v5/actions/workflows/ci.yml)

## What it is

LUNA is a native desktop application. A voice session runs beside a PyQt window: you speak, it answers, and it can act on the machine (open an app, read a file, search the web, set a reminder). Long jobs go to a background task engine so the conversation can continue.

The default conversation uses Gemini Live. Engine & providers can replace it with separate speech recognition, a language model, and a voice. A local recogniser, model, and voice keep the audio on the machine. A hosted endpoint sends it to that service. `setup.py` leaves those extra packages uninstalled.

The header badge reads `Dedsec v5 · LUNA OS` (`APP_VERSION` in `gui/theme.py`).

## Features

| | |
|---|---|
| Voice session | Continuous conversation, mute, push-to-talk, and an optional local wake word. The assistant subtracts its own speaker output from the microphone. |
| Window | Activity log, a content panel, on-screen quizzes and document reviews, and video on the HUD. The centre is a face drawn in software from `core/face_model.obj`, or an arc-reactor page. |
| Your computer | Open and close applications, files, the desktop, browser automation, volume, brightness, media keys, screenshots, and the camera. Reversible actions can be undone. Irreversible ones wait for a confirm button the model cannot press for you. |
| Background work | Tasks are handed to an agent profile in `agents/` (`researcher` or `general`), saved after each round, and can be cancelled, steered, or resumed. |
| Routines | Startup, idle, and clock rules, with quiet hours. The built-in ones are an opening briefing, an idle check-in, and a news watch. |
| Providers | Gemini Live by default. Optional pipeline: Whisper, Piper, the operating-system voice, or ElevenLabs, plus any OpenAI-compatible endpoint (Ollama, LM Studio, llama.cpp, vLLM, and the hosted APIs listed in `providers/llm_openai.py`). |
| Plugins | One file in `plugins/` with a `PLUGIN` dict and a `run()` function. It is loaded on the next launch. See `plugins/_template.py`. |
| Phone | A local HTTPS dashboard for a phone on the same network. Port 8000 redirects to port 8001. Commands are paired with a code. |
| Memory | Preferences and notes stay in a local JSON file. The prompt carries a short slice; the rest is fetched by search. |

Shipped plugins: quiz, document review, pomodoro, water reminder, spreadsheet writer, a webcam calorie estimate, and a screen chat takeover. Built-in actions live in `actions/` and register themselves (web search, weather, YouTube, files, messaging, flights, Steam and Epic updates, a code helper, and a coding agent, among others).

The assistant is written to answer in the language you spoke. Speech recognition can detect that language per utterance, and a Piper voice follows it when one is installed for that language.

## Tech stack

| | |
|---|---|
| Language | Python 3.11 or newer. `setup.py` is tested through 3.13; a newer interpreter warns and continues. |
| UI | PyQt6 and PyQt6-WebEngine, on the Qt thread only |
| Default voice | Google Gemini Live (`google-genai`), microphone and speaker via `sounddevice` |
| Browser | Playwright (Chromium and Firefox) |
| Phone dashboard | FastAPI, uvicorn, cryptography |
| Everything else | Declared in `requirements.txt`, with Windows-only packages skipped on other systems |

`setup.py` does not install `faster-whisper`, `piper-tts`, or `openwakeword`. `requirements.txt` also comments `pandas`, `pydub`, and `mediapipe` as optional. System voices (SAPI, `say`, espeak-ng) need no extra Python package.

## Quick start

Python 3.11 or newer, a microphone, and speakers. Works on Windows, macOS, and Linux, with the limits in [Roadmap](#roadmap).

```bash
git clone https://github.com/Jithin-J-Nair/Luna-AI-v5.git
cd Luna-AI-v5
python3 setup.py
python3 main.py
```

On Windows, if `python3` is not on `PATH`:

```bat
py -3.11 setup.py
py -3.11 main.py
```

`setup.py` installs `requirements.txt` for the operating system you are on, then installs the Playwright browsers. If the browser download fails, the rest of the app still runs; retry with:

```bash
python3 -m playwright install chromium firefox
```

Install by hand, without `setup.py`:

```bash
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium firefox
python3 main.py
```

On first launch a setup screen asks for a Gemini API key. Submit a key, or leave it empty: an empty key is stored as `local_only` and the Engine & providers panel opens so you can choose a local stack.

Linux voice controls shell out to tools you install yourself: `pactl` (volume), `brightnessctl` (brightness), `systemd-run` or `at` (reminders), and `xdg-open` (URLs). macOS uses `osascript` for those. Safari automation additionally needs `python3 -m playwright install webkit`.

The wake word is off until you enable it under Wake word. That downloads `openwakeword` and the model id `hey_jarvis` (`core/wake_word.py`). The on-screen text calls the phrase "Hey Luna".

## Configuration

Keys are not read from the environment. The app writes them to `config/api_keys.json` through `memory/config_manager.py`. That file is gitignored. Leave it uncommitted, and keep its contents out of issues.

Names only. Values stay on your machine.

| Key | Role |
|---|---|
| `os_system` | Operating system recorded by the setup screen |
| `gemini_api_key` | Gemini API key |
| `local_only` | Set when setup is finished with no key |
| `assistant_name`, `user_name` | What it calls itself, and you |
| `voice_name` | Gemini Live voice: `Charon`, `Puck`, `Kore`, `Fenrir`, `Aoede` |
| `wake_word_enabled`, `push_to_talk_enabled` | Wake word and hold-to-talk |
| `input_device`, `output_device` | Microphone and speaker names; empty means the system default |
| `hud_style` | `face` or `core` |
| `ui_scale` | Interface scale applied on the next launch; `0` means derive it from the screen |
| `thinking_enabled` | Live-session thinking toggle |
| `proactive_audio` | Whether an utterance that was not addressed to the assistant is ignored |
| `turn_tuning` | Object: `enabled`, `silence_ms`, `prefix_ms`, `end_sensitivity`, `start_sensitivity` |
| `media_resolution` | `default`, `low`, `medium`, or `high` for camera and screen frames |
| `morning_brief_enabled` | Opening briefing |
| `user_tz_offset_min` | UTC offset in minutes, sent when a server body is used |
| `plugins_enabled` | Per-plugin on/off. A new plugin is on until turned off |
| `plugin_config` | Per-plugin settings, keyed by namespace |
| `providers` | Engine choice and credentials. See below |

`providers` fields:

| Field | Role |
|---|---|
| `mode` | `gemini` (default) or `pipeline` |
| `pipeline` | `stt`, `llm`, and `tts` provider ids |
| `creds` | Per-provider settings: `base_url`, `model`, `api_key`. Hosted services need `api_key`. A local server often needs none |
| `sidecar` | Provider for one-shot calls (screen reading, documents, code) when you do not want those on Gemini |
| `sidecar_first` | Try that provider before Gemini |
| `coding` | Provider for the coding agent; empty uses the sidecar |

Provider API keys live in `providers.creds`, not in the environment. The same rule covers plugin secrets under `plugin_config`.

Also never commit `config/certs/` (dashboard TLS key), `config/whatsapp_web/` (a linked WhatsApp session), `**/token*.json`, or `**/client_secret*.json`. Those paths are in `.gitignore`.

## Project structure

```text
.
├── actions/           Built-in tools, one file each, loaded at startup
├── agents/            Markdown profiles for background tasks
├── assets/            Fonts and the arc-reactor HUD page
├── config/            Icons. api_keys.json is created locally and not committed
├── core/              Session, models, tasks, routines, safety, loaders
├── dashboard/         Phone dashboard (local HTTPS)
├── gui/               Window, HUD, and overlays. Qt thread only
├── memory/            Config helpers and local memory
├── plugins/           Optional tools. A new .py file is picked up on launch
├── providers/         Optional speech and model backends, plus their self-test
├── main.py            Voice session
├── ui.py              LunaUI, the handle tools use to reach the window
├── setup.py           One-time install for this operating system
└── requirements.txt
```

`core/tasks/` is the background task engine. `core/routines/` is the scheduler. `AGENTS.md` is the threading and plugin contract the in-repo coding agent reads; contributors should read it before changing `actions/`, `plugins/`, or `gui/`.

## Roadmap

There is no open issue list and no in-code TODO that describes planned features. The boundaries below are current behaviour.

- On Linux under Wayland, synthetic keyboard and mouse input and screen capture are not available to the app. It reports that limit instead of claiming the click happened (`core/platform_support.py`).
- On macOS, driving the keyboard needs Accessibility, and seeing the screen needs Screen Recording, both under System Settings.
- `setup.py` does not install the local wake word or the local voice packages. Both are opt-in from the settings panel.
- `python -m core.cloud` runs tasks and routines on a server you operate. Deploy, install, and pair commands are in that module. The desktop plugins it names, `plugins/cloud_agent.py` and `plugins/telegram_remote.py`, are absent from this repository.
- Some actions are tied to one operating system. Steam and Epic updates and the Windows accessibility tools are Windows-shaped; reminders use Task Scheduler, LaunchAgents, or systemd depending on the host.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Open or claim an issue first for anything that is not a trivial fix. The code of conduct is [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Report vulnerabilities through GitHub Security Advisories, as described in [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE). Copyright (c) 2026 Jithin J Nair.

## Author

Built by [Jithin J Nair](https://github.com/Jithin-J-Nair).
