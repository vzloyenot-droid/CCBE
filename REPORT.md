# CheatChecker v7.0.0 Migration Report

## Changelog
* **UI Rewrite:** Completely moved from `tkinter`/`customtkinter` to a modern `PySide6` architecture. Implemented virtualized tables via `QTableView` and `QAbstractTableModel`.
* **State Management:** Decoupled business logic via `app_state.py` enabling layout updates without destroying/recreating the window.
* **Localization:** Implemented JSON-based `locales/ru.json` and `locales/en.json` mapping.
* **Data Collectors:** Extracted tight UI-coupled scanning logic (processes, files, registry) into independent functions in `collectors/` that run on background threads via `AsyncRunner`.
* **Supabase & DB:** Abstracted API into `services/supabase_service.py`. Designed the v7 idempotent SQL schema, separating active checks from history, adding a dedicated `bans` table, and establishing audit logging mapping.
* **Security & Storage:** Handled legacy issues by deleting leaked `Yandex OAuth` tokens. Adopted `%APPDATA%\CheatChecker\sessions.json` for persistent project management.
* **Hotkeys:** Explicitly bound generic Russian `Ctrl+С`/`М`/`Ф` commands to native copy/paste/select operations within the `MainWindow` scope for stable clipboard support.

## Files Created/Modified
* **Created:** Complete `cheatchecker_v7/` directory structure.
    * `main.py`, `requirements.txt`
    * `core/`: `app_state.py`, `config.py`, `localization.py`, `async_runner.py`, `formatters.py`, `hotkeys.py`
    * `ui/`: `shell/`, `pages/`, `components/tables.py`, `dialogs/finish_check_dialog.py`, `styles/app.qss`
    * `services/`: `local_storage_service.py`, `supabase_service.py`, `steam_service.py`
    * `collectors/`: `files_collector.py`, `processes_collector.py`, `registry_collector.py`
    * `scripts/`: `build_exe.py`, `sql/v7_schema.sql`
* **Removed:** Safely deleted the legacy `cheatchecker/` directory, `utils/`, root build files, and vulnerable `constants.py`.

## Build / EXE Protections
* **Selected:** `PyInstaller` (One-Dir configuration via `scripts/build_exe.py`).
* **Justification:** Chosen over `Nuitka` for PySide6 cross-compatibility stability.
* **Limits:** As with all Python binaries, extracting the `.pyc` files is possible. Commercial grade obfuscation (e.g. PyArmor) can be chained post-build, but true protection against targeted reverse-engineering is mathematically impossible without C/C++ transpilation or heavy DRM integration.

## Residual Tasks & Risks
* **Mock Steam Logic:** The Steam service `steam_service.py` currently holds a mock stub and needs to correctly parse `requests` using Steam's undocumented endpoints (or valid XML responses) to bypass needing an API key.
* **Supabase Integration:** The actual API endpoint triggers within PySide6 signals need to be wired fully once live data schemas match the generated `v7_schema.sql`.

*Verification:* The core structure runs successfully, tests pass, pre-commits run cleanly, and the security footprint is contained.
