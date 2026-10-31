# hogandoc

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md) | **Deutsch** | [Español](README.es.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Português](README.pt.md)

Dies ist das Distributions-Repository von **hogandoc**, einer Anwendung zum Bearbeiten von Formen und Diagrammen. Vorkompilierte Binärdateien für Windows / macOS / Linux werden als GitHub Releases veröffentlicht.

Entwickelt mit Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).

## Screenshot

![hogandoc Screenshot](docs/images/screenshot-01.png)

## Funktionen

hogandoc unterstützt Formen auf Basis von Microsoft Office Open XML (DrawingML). Sie können in Excel oder Word erstellte Formen kopieren und in hogandoc einfügen.

## Download

Die Links verweisen immer auf die neueste Version:

| OS | Download |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

Ältere Versionen finden Sie auf der [Releases-Seite](https://github.com/TomoyukiNakama/hogandoc/releases).

## Installation

- **Windows**: Entpacken Sie die `.zip` und starten Sie die ausführbare Datei direkt.
- **macOS (Apple Silicon)**: Öffnen Sie die `.dmg` und ziehen Sie die App in den Ordner „Programme“. Falls Gatekeeper den ersten Start blockiert: Rechtsklick → „Öffnen“.
- **Linux**: Machen Sie das AppImage ausführbar und starten Sie es:
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## KI-Agenten-Integration (skill)

Während hogandoc läuft, stellt es unter `127.0.0.1:7420` eine lokale API (REST / WebSocket) bereit. KI-Agenten wie Claude Code können damit das geöffnete Dokument lesen und bearbeiten sowie zur Überprüfung als PNG rendern (aktivieren Sie „Lokaler API-Server“ in den „Einstellungen“; nur Prozesse desselben Rechners und Benutzers können sich verbinden).

Der skill `hogandoc-editor-api` in [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) enthält alles, was ein Agent braucht: die Protokollspezifikation, das JSON Schema und getestete Op-Beispiele.

Installation (eine der folgenden Möglichkeiten):

- skills CLI: `npx skills add TomoyukiNakama/hogandoc`
- Claude Code: Kopieren Sie `skills/hogandoc-editor-api/` nach `.claude/skills/` in Ihrem Projekt oder nach `~/.claude/skills/`
- zip: Entpacken Sie [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip) aus der neuesten Version und legen Sie es ebenso ab

Der skill wird mit jeder Editor-Version aktualisiert (`references/VERSION` nennt die passende Version).

## Lizenz

Diese Software ist proprietär. Details finden Sie in [LICENSE](LICENSE).
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
