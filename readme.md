# LUNA

LUNA is a desktop-first, voice-driven AI assistant built with Python and PyQt.
It supports real-time conversation, background tasks, routines, local/remote model providers, and direct system automation.

## Highlights

- Real-time voice interaction with low latency
- Cross-platform support (Windows, macOS, Linux)
- Background task engine with checkpoints and recovery
- Routine engine for scheduled and context-driven actions
- Provider pipeline (STT + LLM + TTS) with local and hosted options
- Plugin architecture for rapid capability expansion
- On-screen HUD, content panel, and activity timeline

## System Architecture

LUNA is organized into clear runtime layers:

- `main.py` orchestrates session lifecycle, voice flow, and dispatch.
- `ui.py` + `gui/` own rendering and interaction on the Qt main thread.
- `actions/` contains built-in computer-driving capabilities.
- `plugins/` contains optional extensions and feature modules.
- `core/` contains shared infrastructure (model calls, memory, routines, tasks, safety boundaries, loaders).
- `providers/` contains optional alternative engine components and compatibility layers.
- `memory/` stores persistent local state.

## Core Capabilities

### 1) Voice Session
- Listen, reason, and respond in one continuous loop
- Push-to-talk and wake-word modes
- Session continuity across temporary interruptions

### 2) Task Engine
- Runs long operations outside the foreground conversation
- Persists progress step-by-step
- Supports cancellation, steering, and resumed execution

### 3) Routine Engine
- Time-based or event-driven automated behavior
- Quiet hours and deferred execution windows
- Unified scheduling for reminders, prompts, and background work

### 4) Desktop and App Control
- Open, focus, and close applications by intent
- Keyboard/mouse shortcuts and common desktop actions
- Browser, files, reminders, weather, and utility operations

### 5) Memory
- Persistent local user and session context
- Retrieval-oriented memory usage for scalable prompts
- Manual inspection and management support

## Quick Start

```bash
git clone <repo-url>
cd <project-folder>
python3 setup.py
python3 main.py
```

If you prefer manual installation:

```bash
pip install -r requirements.txt
python3 main.py
```

## Requirements

- Python 3.11+
- Working microphone and speaker setup
- OS support: Windows, macOS, Linux
- Gemini API key for Gemini-backed operation

Optional:
- Local model/runtime stack for offline or self-hosted operation
- Wake-word package and local voice packages as needed

## Repository Layout

```text
.
├── actions/         # Built-in assistant skills
├── agents/          # Task-agent definitions
├── core/            # Shared engine, memory, safety, and runtime utilities
├── dashboard/       # Remote control interface
├── gui/             # Main window, HUD, overlays, widgets
├── memory/          # Persistent local data
├── plugins/         # Optional extension modules
├── providers/       # Optional provider and pipeline modules
├── config/          # Local configuration
├── main.py
└── ui.py
```

## Data and Privacy

LUNA stores operational data locally in this project workspace (configuration, memory, and task state).
Network usage depends on the selected provider stack and model configuration.

## Maintainer

Created and maintained by **Jithin J Nair**.
