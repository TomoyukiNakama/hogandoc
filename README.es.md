# hogandoc

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | **Español** | [Français](README.fr.md) | [Italiano](README.it.md) | [Português](README.pt.md)

Este es el repositorio de distribución de **hogandoc**, una aplicación de edición de formas y diagramas. Los binarios precompilados para Windows / macOS / Linux se publican como GitHub Releases.

Desarrollado con Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).

## Captura de pantalla

![Captura de pantalla de hogandoc](docs/images/screenshot-01.png)

## Funciones

hogandoc es compatible con formas basadas en Microsoft Office Open XML (DrawingML). Puede copiar formas creadas en Excel o Word y pegarlas en hogandoc.

## Descarga

Estos enlaces siempre apuntan a la versión más reciente:

| OS | Descarga |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

Consulte la [página de Releases](https://github.com/TomoyukiNakama/hogandoc/releases) para versiones anteriores.

## Instalación

- **Windows**: Descomprima el `.zip` y ejecute directamente el archivo ejecutable.
- **macOS (Apple Silicon)**: Abra el `.dmg` y arrastre la aplicación a la carpeta Aplicaciones. Si Gatekeeper la bloquea en el primer inicio, haga clic derecho → Abrir.
- **Linux**: Dé permisos de ejecución al AppImage y ejecútelo:
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## Integración con agentes de IA (skill)

Mientras se ejecuta, hogandoc ofrece una API local (REST / WebSocket) en `127.0.0.1:7420` para que agentes de IA como Claude Code puedan leer y editar el documento abierto y renderizarlo como PNG para verificarlo (active «Servidor API local» en «Configuración»; solo pueden conectarse procesos del mismo equipo y usuario).

El skill `hogandoc-editor-api` de [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) reúne todo lo que un agente necesita: la especificación del protocolo, el JSON Schema y ejemplos de Op probados.

Instálelo de una de estas formas:

- skills CLI: `npx skills add TomoyukiNakama/hogandoc`
- Claude Code: copie `skills/hogandoc-editor-api/` en `.claude/skills/` de su proyecto o en `~/.claude/skills/`
- zip: descomprima [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip) de la versión más reciente y colóquelo de la misma manera

El skill se actualiza con cada versión del editor (`references/VERSION` indica la versión correspondiente).

## Licencia

Este software es propietario. Consulte [LICENSE](LICENSE) para más detalles.
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
