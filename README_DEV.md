# CheatChecker v7.0.0

A professional rewrite of the CheatChecker application from `tkinter` to `PySide6`.

## Architecture
- `core/`: State management, hotkeys, localization, config, thread pool (AsyncRunner).
- `ui/`: PySide6 GUI components (shell, pages, tables, dialogs, styles).
- `services/`: API adapters (Supabase, Steam) and local AppData storage.
- `collectors/`: Decoupled pure Python functions for gathering system forensics.
- `scripts/`: SQL schema migrations and build utilities.

## Requirements
`pip install -r requirements.txt`
`pip install pyinstaller` (For building)

## Build
Run `python cheatchecker_v7/scripts/build_exe.py`
