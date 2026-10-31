# hogandoc

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Español](README.es.md) | **Français** | [Italiano](README.it.md) | [Português](README.pt.md)

Ceci est le dépôt de distribution de **hogandoc**, une application d’édition de formes et de diagrammes. Des binaires précompilés pour Windows / macOS / Linux sont publiés sous forme de GitHub Releases.

Développé avec Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).

## Capture d’écran

![Capture d’écran de hogandoc](docs/images/screenshot-01.png)

## Fonctionnalités

hogandoc prend en charge les formes basées sur Microsoft Office Open XML (DrawingML). Vous pouvez copier des formes créées dans Excel ou Word et les coller dans hogandoc.

## Téléchargement

Ces liens pointent toujours vers la dernière version :

| OS | Téléchargement |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

Consultez la [page Releases](https://github.com/TomoyukiNakama/hogandoc/releases) pour les versions précédentes.

## Installation

- **Windows** : Décompressez le `.zip` et lancez directement l’exécutable.
- **macOS (Apple Silicon)** : Ouvrez le `.dmg` et faites glisser l’application dans le dossier Applications. Si Gatekeeper la bloque au premier lancement, faites un clic droit → Ouvrir.
- **Linux** : Rendez l’AppImage exécutable puis lancez-la :
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## Intégration avec des agents IA (skill)

Pendant son exécution, hogandoc fournit une API locale (REST / WebSocket) sur `127.0.0.1:7420`, ce qui permet à des agents IA comme Claude Code de lire et modifier le document ouvert et de le rendre en PNG pour vérification (activez « Serveur API local » dans « Paramètres » ; seuls les processus de la même machine et du même utilisateur peuvent se connecter).

Le skill `hogandoc-editor-api` situé dans [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) regroupe tout ce dont un agent a besoin : la spécification du protocole, le JSON Schema et des exemples d’Op testés.

Installation (au choix) :

- skills CLI : `npx skills add TomoyukiNakama/hogandoc`
- Claude Code : copiez `skills/hogandoc-editor-api/` dans `.claude/skills/` de votre projet ou dans `~/.claude/skills/`
- zip : décompressez [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip) depuis la dernière version et placez-le de la même manière

Le skill est mis à jour à chaque version de l’éditeur (`references/VERSION` indique la version correspondante).

## Licence

Ce logiciel est propriétaire. Voir [LICENSE](LICENSE) pour plus de détails.
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
