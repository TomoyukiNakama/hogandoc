# hogandoc

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [Italiano](README.it.md) | **Português**

Este é o repositório de distribuição do **hogandoc**, um aplicativo de edição de formas e diagramas. Binários pré-compilados para Windows / macOS / Linux são publicados como GitHub Releases.

Desenvolvido com Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).

## Captura de tela

![Captura de tela do hogandoc](docs/images/screenshot-01.png)

## Recursos

O hogandoc oferece suporte a formas baseadas no Microsoft Office Open XML (DrawingML). Você pode copiar formas criadas no Excel ou no Word e colá-las no hogandoc.

## Download

Estes links sempre apontam para a versão mais recente:

| OS | Download |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

Consulte a [página de Releases](https://github.com/TomoyukiNakama/hogandoc/releases) para versões anteriores.

## Instalação

- **Windows**: Extraia o `.zip` e execute o arquivo executável diretamente.
- **macOS (Apple Silicon)**: Abra o `.dmg` e arraste o aplicativo para a pasta Aplicativos. Se o Gatekeeper bloqueá-lo na primeira execução, clique com o botão direito → Abrir.
- **Linux**: Torne o AppImage executável e execute-o:
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## Integração com agentes de IA (skill)

Durante a execução, o hogandoc disponibiliza uma API local (REST / WebSocket) em `127.0.0.1:7420`, permitindo que agentes de IA como o Claude Code leiam e editem o documento aberto e o renderizem como PNG para verificação (ative "Servidor de API local" em "Configurações"; somente processos do mesmo computador e do mesmo usuário podem se conectar).

O skill `hogandoc-editor-api` em [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) reúne tudo de que um agente precisa: a especificação do protocolo, o JSON Schema e exemplos de Op testados.

Instale de uma das seguintes formas:

- skills CLI: `npx skills add TomoyukiNakama/hogandoc`
- Claude Code: copie `skills/hogandoc-editor-api/` para `.claude/skills/` do seu projeto ou para `~/.claude/skills/`
- zip: extraia [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip) da versão mais recente e coloque-o da mesma forma

O skill é atualizado a cada versão do editor (`references/VERSION` indica a versão correspondente).

## Licença

Este software é proprietário. Consulte [LICENSE](LICENSE) para mais detalhes.
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
