# ROSE

ROSE is a standalone Windows launcher and runtime with a rose-inspired interface for configuring and running a compatible game installation. Version 1.0 keeps its launcher configuration, game data and shader cache separate from NEXAVERSE.

## Features

- Graphics presets and individual controls for image quality, rendering, frame generation, display, input and performance.
- Series S, Series X and PS5 Pro console profiles, alongside custom graphics settings.
- In-game F10 settings and F9 performance overlays with ROSE branding and rose-gold colors.
- Shader preparation and progress information, plus graphics-memory guidance.
- Save discovery, folder browsing, preview, import, backup and restore.
- Mod discovery and controls, system diagnostics, runtime dependency checks, and controller and keyboard settings.
- Discord community and donation links.

## How it works

Open `ROSE.exe`, choose a compatible game folder, and review settings before selecting Play. The launcher starts the bundled `ROSE-runtime.exe` with the chosen configuration. Save data and launcher settings are stored separately under the ROSE application data folder; optional save import previews changes and backs up existing saves. Shader preparation can be started from the launcher. In game, F9 shows performance information and F10 opens the settings overlay.

The launcher is built using Tauri, Rust, TypeScript and Vite. Its runtime uses Rust and graphics components to run the configured title. The complete source tree and third-party notices must accompany any distributed build. Game files are not included.

ROSE checks its GitHub releases for new versions. Updates display download progress, verify the release checksum and matching launcher/runtime builds, back up saves, and restart after installation.

## Building releases

Build the runtime and launcher from the source tree with the same build identity. Set the release version in the launcher and updater, then use `python scripts/package-rose.py --assets <runtime-assets-folder> --output <release-folder>` to produce `ROSE-win64.zip` and `SHA256SUMS.txt`. The assets folder must contain the redistributable D3D12 and SDL3 files, licenses, and the matching shader pack. Publish both generated files on the corresponding GitHub release. Keep game files, settings, saves, caches, and local runtime downloads out of release assets. The release archive and checksum are checked before an update is installed.
