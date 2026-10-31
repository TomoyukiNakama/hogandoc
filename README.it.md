# hogandoc

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | **Italiano** | [Português](README.pt.md)

Questo è il repository di distribuzione di **hogandoc**, un’applicazione per la modifica di forme e diagrammi. I binari precompilati per Windows / macOS / Linux sono pubblicati come GitHub Releases.

Sviluppato con Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).

## Screenshot

![Screenshot di hogandoc](docs/images/screenshot-01.png)

## Funzionalità

hogandoc supporta le forme basate su Microsoft Office Open XML (DrawingML). È possibile copiare forme create in Excel o Word e incollarle in hogandoc.

## Download

Questi link puntano sempre all’ultima versione:

| OS | Download |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

Per le versioni precedenti consultare la [pagina Releases](https://github.com/TomoyukiNakama/hogandoc/releases).

## Installazione

- **Windows**: Estrarre il `.zip` e avviare direttamente l’eseguibile.
- **macOS (Apple Silicon)**: Aprire il `.dmg` e trascinare l’app nella cartella Applicazioni. Se Gatekeeper la blocca al primo avvio, fare clic con il tasto destro → Apri.
- **Linux**: Rendere eseguibile l’AppImage e avviarla:
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## Integrazione con agenti IA (skill)

Durante l’esecuzione, hogandoc fornisce un’API locale (REST / WebSocket) su `127.0.0.1:7420`, così agenti IA come Claude Code possono leggere e modificare il documento aperto e renderizzarlo in PNG per verificarlo (attivare «Server API locale» in «Impostazioni»; possono connettersi solo processi dello stesso computer e dello stesso utente).

Lo skill `hogandoc-editor-api` in [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) raccoglie tutto ciò che serve a un agente: la specifica del protocollo, il JSON Schema ed esempi di Op testati.

Installazione (una delle seguenti):

- skills CLI: `npx skills add TomoyukiNakama/hogandoc`
- Claude Code: copiare `skills/hogandoc-editor-api/` in `.claude/skills/` del progetto o in `~/.claude/skills/`
- zip: estrarre [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip) dall’ultima versione e posizionarlo allo stesso modo

Lo skill viene aggiornato a ogni versione dell’editor (`references/VERSION` indica la versione corrispondente).

## Licenza

Questo software è proprietario. Vedere [LICENSE](LICENSE) per i dettagli.
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
