# hogandoc

[English](README.md) | [日本語](README.ja.md) | **简体中文** | [繁體中文](README.zh-TW.md) | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Português](README.pt.md)

这是图形编辑软件 **hogandoc** 的发布仓库。适用于 Windows / macOS / Linux 的预编译二进制文件通过 GitHub Release 发布。

使用 Rust、[GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui)、[GPUI Kit](https://github.com/longbridge/gpui-kit) 开发。

## 截图

![hogandoc 截图](docs/images/screenshot-01.png)

## 功能

hogandoc 支持基于 Microsoft Office Open XML 的图形（DrawingML）。您可以复制在 Excel 或 Word 中创建的图形并粘贴到 hogandoc 中。

## 下载

以下链接始终指向最新版本：

| OS | 下载 |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

旧版本请参阅 [Releases 页面](https://github.com/TomoyukiNakama/hogandoc/releases)。

## 安装

- **Windows**：解压 `.zip` 后直接运行可执行文件。
- **macOS (Apple Silicon)**：打开 `.dmg`，将应用拖入"应用程序"文件夹。首次启动时如被 Gatekeeper 阻止，请右键点击 →"打开"。
- **Linux**：为 AppImage 添加执行权限后运行：
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## AI 代理集成（skill）

hogandoc 运行时会在 `127.0.0.1:7420` 提供本地 API（REST / WebSocket），Claude Code 等 AI 代理可以读写当前打开的文档，并将其渲染为 PNG 进行确认（请在"设置"中启用"本地 API 服务器"；仅允许同一台电脑、同一用户的进程连接）。

[`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) 中的 skill `hogandoc-editor-api` 汇集了代理所需的全部前提知识：协议规范、JSON Schema 以及经过测试的 Op 示例。

安装方式（任选其一）：

- skills CLI：`npx skills add TomoyukiNakama/hogandoc`
- Claude Code：将 `skills/hogandoc-editor-api/` 复制到项目的 `.claude/skills/` 或 `~/.claude/skills/`
- zip：从最新版本解压 [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip) 并以同样方式放置

skill 随编辑器每次发布而更新（`references/VERSION` 中注明对应版本）。

## 许可证

本软件为专有软件。详情请参阅 [LICENSE](LICENSE)。
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
