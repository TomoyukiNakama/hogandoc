# hogandoc

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | **한국어** | [Deutsch](README.de.md) | [Español](README.es.md) | [Français](README.fr.md) | [Italiano](README.it.md) | [Português](README.pt.md)

도형 편집 소프트웨어 **hogandoc**의 배포 저장소입니다. Windows / macOS / Linux용 빌드된 바이너리를 GitHub Release로 공개하고 있습니다.

Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit)로 개발되었습니다.

## 스크린샷

![hogandoc 스크린샷](docs/images/screenshot-01.png)

## 기능

hogandoc는 Microsoft Office Open XML 기반 도형(DrawingML)을 지원합니다. Excel이나 Word에서 만든 도형을 복사하여 hogandoc에 붙여넣을 수 있습니다.

## 다운로드

아래 링크는 항상 최신 릴리스를 가리킵니다:

| OS | 다운로드 |
|----|----------|
| Windows (x86_64) | [zip](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-linux-x86_64.AppImage) |

이전 버전은 [Releases 페이지](https://github.com/TomoyukiNakama/hogandoc/releases)를 참조하세요.

## 설치

- **Windows**: `.zip`의 압축을 풀고 실행 파일을 직접 실행합니다.
- **macOS (Apple Silicon)**: `.dmg`를 열고 앱을 "응용 프로그램" 폴더로 드래그합니다. 처음 실행할 때 Gatekeeper가 차단하면 마우스 오른쪽 버튼 클릭 → "열기"를 선택합니다.
- **Linux**: AppImage에 실행 권한을 부여한 후 실행합니다:
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## AI 에이전트 연동 (skill)

hogandoc는 실행 중에 `127.0.0.1:7420`에서 로컬 API(REST / WebSocket)를 제공하므로, Claude Code 등의 AI 에이전트가 열려 있는 문서를 읽고 쓰거나 PNG로 렌더링하여 확인할 수 있습니다("설정"에서 "로컬 API 서버"를 활성화하세요. 같은 PC, 같은 사용자의 프로세스만 연결할 수 있습니다).

[`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/)의 skill `hogandoc-editor-api`에는 에이전트에 필요한 모든 사전 지식(프로토콜 사양, JSON Schema, 테스트된 Op 예제)이 포함되어 있습니다.

설치 방법 (택1):

- skills CLI: `npx skills add TomoyukiNakama/hogandoc`
- Claude Code: `skills/hogandoc-editor-api/`를 프로젝트의 `.claude/skills/` 또는 `~/.claude/skills/`에 복사
- zip: 최신 릴리스의 [`hogandoc-editor-api-skill.zip`](https://github.com/TomoyukiNakama/hogandoc/releases/latest/download/hogandoc-editor-api-skill.zip)의 압축을 풀어 같은 방식으로 배치

skill은 에디터 릴리스마다 업데이트됩니다(`references/VERSION`에 대응 버전이 기재되어 있습니다).

## 라이선스

본 소프트웨어는 독점 소프트웨어입니다. 자세한 내용은 [LICENSE](LICENSE)를 참조하세요.
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
