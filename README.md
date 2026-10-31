# hogandoc

**English** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Português](README.pt.md)

This is the distribution repository for **hogandoc**, a shape/diagram editing application. Prebuilt binaries for Windows / macOS / Linux are published as GitHub Releases.

Built with Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).

## Screenshot

![hogandoc screenshot](docs/images/screenshot-01.png)

## Features

hogandoc now supports shapes based on Microsoft Office Open XML (DrawingML). You can copy shapes created in Excel or Word and paste them into hogandoc.

## Download

Always points to the latest release:

| OS | Download |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

See the [Releases page](https://github.com/TomoyukiNakama/hogandoc/releases) for previous versions.

## Installation

- **Windows**: Extract the `.zip` and launch the executable directly.
- **macOS (Apple Silicon)**: Open the `.dmg` and drag the app into Applications. On first launch, if Gatekeeper blocks it, right-click → Open.
- **Linux**: Make the AppImage executable and run it:
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## AI agent integration (skill)

While running, hogandoc serves a local API (REST / WebSocket) on `127.0.0.1:7420` so AI agents such as Claude Code can read and edit the open document and render it to PNG for verification (enable "local API server" in Settings; only processes on the same machine and user can connect).

The `hogandoc-editor-api` skill in [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) bundles everything an agent needs: the protocol spec, JSON Schema and tested Op examples.

Install with one of:

- skills CLI: `npx skills add TomoyukiNakama/hogandoc`
- Claude Code: copy `skills/hogandoc-editor-api/` into your project's `.claude/skills/` or `~/.claude/skills/`
- zip: extract [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip) from the latest release and place it the same way

The skill is refreshed on every editor release (`references/VERSION` names the matching version).

## License

This software is proprietary. See [LICENSE](LICENSE) for details.
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
