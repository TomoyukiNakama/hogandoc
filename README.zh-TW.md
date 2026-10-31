# hogandoc

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | **繁體中文** | [한국어](README.ko.md) | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Português](README.pt.md)

這是圖形編輯軟體 **hogandoc** 的發佈儲存庫。適用於 Windows / macOS / Linux 的預先建置二進位檔透過 GitHub Release 發佈。

使用 Rust、[GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui)、[GPUI Kit](https://github.com/longbridge/gpui-kit) 開發。

## 螢幕截圖

![hogandoc 螢幕截圖](docs/images/screenshot-01.png)

## 功能

hogandoc 支援以 Microsoft Office Open XML 為基礎的圖形（DrawingML）。您可以複製在 Excel 或 Word 中建立的圖形並貼到 hogandoc 中。

## 下載

以下連結一律指向最新版本：

| OS | 下載 |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

舊版本請參閱 [Releases 頁面](https://github.com/TomoyukiNakama/hogandoc/releases)。

## 安裝

- **Windows**：解壓縮 `.zip` 後直接執行可執行檔。
- **macOS (Apple Silicon)**：開啟 `.dmg`，將 App 拖曳到「應用程式」資料夾。首次啟動時若遭 Gatekeeper 阻擋，請按右鍵 →「打開」。
- **Linux**：為 AppImage 加上執行權限後執行：
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## AI 代理整合（skill）

hogandoc 執行時會在 `127.0.0.1:7420` 提供本機 API（REST / WebSocket），Claude Code 等 AI 代理可以讀寫目前開啟的文件，並將其算繪為 PNG 進行確認（請在「設定」中啟用「本機 API 伺服器」；僅允許同一台電腦、同一使用者的程序連線）。

[`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) 中的 skill `hogandoc-editor-api` 彙整了代理所需的全部前提知識：通訊協定規格、JSON Schema 以及經過測試的 Op 範例。

安裝方式（擇一）：

- skills CLI：`npx skills add TomoyukiNakama/hogandoc`
- Claude Code：將 `skills/hogandoc-editor-api/` 複製到專案的 `.claude/skills/` 或 `~/.claude/skills/`
- zip：從最新版本解壓縮 [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip) 並以相同方式放置

skill 會隨編輯器每次發佈而更新（`references/VERSION` 中註明對應版本）。

## 授權

本軟體為專有軟體。詳情請參閱 [LICENSE](LICENSE)。
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
