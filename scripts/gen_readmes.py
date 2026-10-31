#!/usr/bin/env python3
"""
hogandoc 多言語 README 生成スクリプト

使い方:
  python3 scripts/gen_readmes.py

動作:
  - README.md（英語）と README.ja.md（日本語）は本文を手で編集する。
    このスクリプトは両者の冒頭の言語切替行だけを差し替える。
  - その他の言語（zh-CN / zh-TW / ko / de / es / fr / it / pt）は、
    下の T の翻訳文からファイル全体を生成する。

README の内容を変えたら、T の各言語の文言も直してから実行すること。
対応言語はエディタ本体（hogandoc-editor の src/locale.rs）に合わせる。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
REL = 'https://github.com/TomoyukiNakama/hogandoc/releases'
DL = REL + '/latest/download/'

# (code, file, label)
LANGS = [
    ('en', 'README.md', 'English'),
    ('ja', 'README.ja.md', '日本語'),
    ('zh-CN', 'README.zh-CN.md', '简体中文'),
    ('zh-TW', 'README.zh-TW.md', '繁體中文'),
    ('ko', 'README.ko.md', '한국어'),
    ('de', 'README.de.md', 'Deutsch'),
    ('es', 'README.es.md', 'Español'),
    ('fr', 'README.fr.md', 'Français'),
    ('it', 'README.it.md', 'Italiano'),
    ('pt', 'README.pt.md', 'Português'),
]

def switcher(cur):
    return ' | '.join(f'**{lab}**' if c == cur else f'[{lab}]({f})' for c, f, lab in LANGS)

T = {
'zh-CN': dict(
    intro='这是图形编辑软件 **hogandoc** 的发布仓库。适用于 Windows / macOS / Linux 的预编译二进制文件通过 GitHub Release 发布。',
    built='使用 Rust、[GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui)、[GPUI Kit](https://github.com/longbridge/gpui-kit) 开发。',
    h_shot='截图', alt='hogandoc 截图',
    h_feat='功能', feat='hogandoc 支持基于 Microsoft Office Open XML 的图形（DrawingML）。您可以复制在 Excel 或 Word 中创建的图形并粘贴到 hogandoc 中。',
    h_dl='下载', latest='以下链接始终指向最新版本：', col_dl='下载', prev='旧版本请参阅 [Releases 页面]({rel})。',
    h_inst='安装',
    win='**Windows**：解压 `.zip` 后直接运行可执行文件。',
    mac='**macOS (Apple Silicon)**：打开 `.dmg`，将应用拖入"应用程序"文件夹。首次启动时如被 Gatekeeper 阻止，请右键点击 →"打开"。',
    linux='**Linux**：为 AppImage 添加执行权限后运行：',
    h_ai='AI 代理集成（skill）',
    ai1='hogandoc 运行时会在 `127.0.0.1:7420` 提供本地 API（REST / WebSocket），Claude Code 等 AI 代理可以读写当前打开的文档，并将其渲染为 PNG 进行确认（请在"设置"中启用"本地 API 服务器"；仅允许同一台电脑、同一用户的进程连接）。',
    ai2='[`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) 中的 skill `hogandoc-editor-api` 汇集了代理所需的全部前提知识：协议规范、JSON Schema 以及经过测试的 Op 示例。',
    how='安装方式（任选其一）：',
    b1='skills CLI：`npx skills add TomoyukiNakama/hogandoc`',
    b2='Claude Code：将 `skills/hogandoc-editor-api/` 复制到项目的 `.claude/skills/` 或 `~/.claude/skills/`',
    b3='zip：从最新版本解压 [`hogandoc-editor-api-skill.zip`]({skill}) 并以同样方式放置',
    upd='skill 随编辑器每次发布而更新（`references/VERSION` 中注明对应版本）。',
    h_lic='许可证', lic='本软件为专有软件。详情请参阅 [LICENSE](LICENSE)。'),
'zh-TW': dict(
    intro='這是圖形編輯軟體 **hogandoc** 的發佈儲存庫。適用於 Windows / macOS / Linux 的預先建置二進位檔透過 GitHub Release 發佈。',
    built='使用 Rust、[GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui)、[GPUI Kit](https://github.com/longbridge/gpui-kit) 開發。',
    h_shot='螢幕截圖', alt='hogandoc 螢幕截圖',
    h_feat='功能', feat='hogandoc 支援以 Microsoft Office Open XML 為基礎的圖形（DrawingML）。您可以複製在 Excel 或 Word 中建立的圖形並貼到 hogandoc 中。',
    h_dl='下載', latest='以下連結一律指向最新版本：', col_dl='下載', prev='舊版本請參閱 [Releases 頁面]({rel})。',
    h_inst='安裝',
    win='**Windows**：解壓縮 `.zip` 後直接執行可執行檔。',
    mac='**macOS (Apple Silicon)**：開啟 `.dmg`，將 App 拖曳到「應用程式」資料夾。首次啟動時若遭 Gatekeeper 阻擋，請按右鍵 →「打開」。',
    linux='**Linux**：為 AppImage 加上執行權限後執行：',
    h_ai='AI 代理整合（skill）',
    ai1='hogandoc 執行時會在 `127.0.0.1:7420` 提供本機 API（REST / WebSocket），Claude Code 等 AI 代理可以讀寫目前開啟的文件，並將其算繪為 PNG 進行確認（請在「設定」中啟用「本機 API 伺服器」；僅允許同一台電腦、同一使用者的程序連線）。',
    ai2='[`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) 中的 skill `hogandoc-editor-api` 彙整了代理所需的全部前提知識：通訊協定規格、JSON Schema 以及經過測試的 Op 範例。',
    how='安裝方式（擇一）：',
    b1='skills CLI：`npx skills add TomoyukiNakama/hogandoc`',
    b2='Claude Code：將 `skills/hogandoc-editor-api/` 複製到專案的 `.claude/skills/` 或 `~/.claude/skills/`',
    b3='zip：從最新版本解壓縮 [`hogandoc-editor-api-skill.zip`]({skill}) 並以相同方式放置',
    upd='skill 會隨編輯器每次發佈而更新（`references/VERSION` 中註明對應版本）。',
    h_lic='授權', lic='本軟體為專有軟體。詳情請參閱 [LICENSE](LICENSE)。'),
'ko': dict(
    intro='도형 편집 소프트웨어 **hogandoc**의 배포 저장소입니다. Windows / macOS / Linux용 빌드된 바이너리를 GitHub Release로 공개하고 있습니다.',
    built='Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit)로 개발되었습니다.',
    h_shot='스크린샷', alt='hogandoc 스크린샷',
    h_feat='기능', feat='hogandoc는 Microsoft Office Open XML 기반 도형(DrawingML)을 지원합니다. Excel이나 Word에서 만든 도형을 복사하여 hogandoc에 붙여넣을 수 있습니다.',
    h_dl='다운로드', latest='아래 링크는 항상 최신 릴리스를 가리킵니다:', col_dl='다운로드', prev='이전 버전은 [Releases 페이지]({rel})를 참조하세요.',
    h_inst='설치',
    win='**Windows**: `.zip`의 압축을 풀고 실행 파일을 직접 실행합니다.',
    mac='**macOS (Apple Silicon)**: `.dmg`를 열고 앱을 "응용 프로그램" 폴더로 드래그합니다. 처음 실행할 때 Gatekeeper가 차단하면 마우스 오른쪽 버튼 클릭 → "열기"를 선택합니다.',
    linux='**Linux**: AppImage에 실행 권한을 부여한 후 실행합니다:',
    h_ai='AI 에이전트 연동 (skill)',
    ai1='hogandoc는 실행 중에 `127.0.0.1:7420`에서 로컬 API(REST / WebSocket)를 제공하므로, Claude Code 등의 AI 에이전트가 열려 있는 문서를 읽고 쓰거나 PNG로 렌더링하여 확인할 수 있습니다("설정"에서 "로컬 API 서버"를 활성화하세요. 같은 PC, 같은 사용자의 프로세스만 연결할 수 있습니다).',
    ai2='[`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/)의 skill `hogandoc-editor-api`에는 에이전트에 필요한 모든 사전 지식(프로토콜 사양, JSON Schema, 테스트된 Op 예제)이 포함되어 있습니다.',
    how='설치 방법 (택1):',
    b1='skills CLI: `npx skills add TomoyukiNakama/hogandoc`',
    b2='Claude Code: `skills/hogandoc-editor-api/`를 프로젝트의 `.claude/skills/` 또는 `~/.claude/skills/`에 복사',
    b3='zip: 최신 릴리스의 [`hogandoc-editor-api-skill.zip`]({skill})의 압축을 풀어 같은 방식으로 배치',
    upd='skill은 에디터 릴리스마다 업데이트됩니다(`references/VERSION`에 대응 버전이 기재되어 있습니다).',
    h_lic='라이선스', lic='본 소프트웨어는 독점 소프트웨어입니다. 자세한 내용은 [LICENSE](LICENSE)를 참조하세요.'),
'de': dict(
    intro='Dies ist das Distributions-Repository von **hogandoc**, einer Anwendung zum Bearbeiten von Formen und Diagrammen. Vorkompilierte Binärdateien für Windows / macOS / Linux werden als GitHub Releases veröffentlicht.',
    built='Entwickelt mit Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).',
    h_shot='Screenshot', alt='hogandoc Screenshot',
    h_feat='Funktionen', feat='hogandoc unterstützt Formen auf Basis von Microsoft Office Open XML (DrawingML). Sie können in Excel oder Word erstellte Formen kopieren und in hogandoc einfügen.',
    h_dl='Download', latest='Die Links verweisen immer auf die neueste Version:', col_dl='Download', prev='Ältere Versionen finden Sie auf der [Releases-Seite]({rel}).',
    h_inst='Installation',
    win='**Windows**: Entpacken Sie die `.zip` und starten Sie die ausführbare Datei direkt.',
    mac='**macOS (Apple Silicon)**: Öffnen Sie die `.dmg` und ziehen Sie die App in den Ordner „Programme“. Falls Gatekeeper den ersten Start blockiert: Rechtsklick → „Öffnen“.',
    linux='**Linux**: Machen Sie das AppImage ausführbar und starten Sie es:',
    h_ai='KI-Agenten-Integration (skill)',
    ai1='Während hogandoc läuft, stellt es unter `127.0.0.1:7420` eine lokale API (REST / WebSocket) bereit. KI-Agenten wie Claude Code können damit das geöffnete Dokument lesen und bearbeiten sowie zur Überprüfung als PNG rendern (aktivieren Sie „Lokaler API-Server“ in den „Einstellungen“; nur Prozesse desselben Rechners und Benutzers können sich verbinden).',
    ai2='Der skill `hogandoc-editor-api` in [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) enthält alles, was ein Agent braucht: die Protokollspezifikation, das JSON Schema und getestete Op-Beispiele.',
    how='Installation (eine der folgenden Möglichkeiten):',
    b1='skills CLI: `npx skills add TomoyukiNakama/hogandoc`',
    b2='Claude Code: Kopieren Sie `skills/hogandoc-editor-api/` nach `.claude/skills/` in Ihrem Projekt oder nach `~/.claude/skills/`',
    b3='zip: Entpacken Sie [`hogandoc-editor-api-skill.zip`]({skill}) aus der neuesten Version und legen Sie es ebenso ab',
    upd='Der skill wird mit jeder Editor-Version aktualisiert (`references/VERSION` nennt die passende Version).',
    h_lic='Lizenz', lic='Diese Software ist proprietär. Details finden Sie in [LICENSE](LICENSE).'),
'es': dict(
    intro='Este es el repositorio de distribución de **hogandoc**, una aplicación de edición de formas y diagramas. Los binarios precompilados para Windows / macOS / Linux se publican como GitHub Releases.',
    built='Desarrollado con Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).',
    h_shot='Captura de pantalla', alt='Captura de pantalla de hogandoc',
    h_feat='Funciones', feat='hogandoc es compatible con formas basadas en Microsoft Office Open XML (DrawingML). Puede copiar formas creadas en Excel o Word y pegarlas en hogandoc.',
    h_dl='Descarga', latest='Estos enlaces siempre apuntan a la versión más reciente:', col_dl='Descarga', prev='Consulte la [página de Releases]({rel}) para versiones anteriores.',
    h_inst='Instalación',
    win='**Windows**: Descomprima el `.zip` y ejecute directamente el archivo ejecutable.',
    mac='**macOS (Apple Silicon)**: Abra el `.dmg` y arrastre la aplicación a la carpeta Aplicaciones. Si Gatekeeper la bloquea en el primer inicio, haga clic derecho → Abrir.',
    linux='**Linux**: Dé permisos de ejecución al AppImage y ejecútelo:',
    h_ai='Integración con agentes de IA (skill)',
    ai1='Mientras se ejecuta, hogandoc ofrece una API local (REST / WebSocket) en `127.0.0.1:7420` para que agentes de IA como Claude Code puedan leer y editar el documento abierto y renderizarlo como PNG para verificarlo (active «Servidor API local» en «Configuración»; solo pueden conectarse procesos del mismo equipo y usuario).',
    ai2='El skill `hogandoc-editor-api` de [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) reúne todo lo que un agente necesita: la especificación del protocolo, el JSON Schema y ejemplos de Op probados.',
    how='Instálelo de una de estas formas:',
    b1='skills CLI: `npx skills add TomoyukiNakama/hogandoc`',
    b2='Claude Code: copie `skills/hogandoc-editor-api/` en `.claude/skills/` de su proyecto o en `~/.claude/skills/`',
    b3='zip: descomprima [`hogandoc-editor-api-skill.zip`]({skill}) de la versión más reciente y colóquelo de la misma manera',
    upd='El skill se actualiza con cada versión del editor (`references/VERSION` indica la versión correspondiente).',
    h_lic='Licencia', lic='Este software es propietario. Consulte [LICENSE](LICENSE) para más detalles.'),
'fr': dict(
    intro='Ceci est le dépôt de distribution de **hogandoc**, une application d’édition de formes et de diagrammes. Des binaires précompilés pour Windows / macOS / Linux sont publiés sous forme de GitHub Releases.',
    built='Développé avec Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).',
    h_shot='Capture d’écran', alt='Capture d’écran de hogandoc',
    h_feat='Fonctionnalités', feat='hogandoc prend en charge les formes basées sur Microsoft Office Open XML (DrawingML). Vous pouvez copier des formes créées dans Excel ou Word et les coller dans hogandoc.',
    h_dl='Téléchargement', latest='Ces liens pointent toujours vers la dernière version :', col_dl='Téléchargement', prev='Consultez la [page Releases]({rel}) pour les versions précédentes.',
    h_inst='Installation',
    win='**Windows** : Décompressez le `.zip` et lancez directement l’exécutable.',
    mac='**macOS (Apple Silicon)** : Ouvrez le `.dmg` et faites glisser l’application dans le dossier Applications. Si Gatekeeper la bloque au premier lancement, faites un clic droit → Ouvrir.',
    linux='**Linux** : Rendez l’AppImage exécutable puis lancez-la :',
    h_ai='Intégration avec des agents IA (skill)',
    ai1='Pendant son exécution, hogandoc fournit une API locale (REST / WebSocket) sur `127.0.0.1:7420`, ce qui permet à des agents IA comme Claude Code de lire et modifier le document ouvert et de le rendre en PNG pour vérification (activez « Serveur API local » dans « Paramètres » ; seuls les processus de la même machine et du même utilisateur peuvent se connecter).',
    ai2='Le skill `hogandoc-editor-api` situé dans [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) regroupe tout ce dont un agent a besoin : la spécification du protocole, le JSON Schema et des exemples d’Op testés.',
    how='Installation (au choix) :',
    b1='skills CLI : `npx skills add TomoyukiNakama/hogandoc`',
    b2='Claude Code : copiez `skills/hogandoc-editor-api/` dans `.claude/skills/` de votre projet ou dans `~/.claude/skills/`',
    b3='zip : décompressez [`hogandoc-editor-api-skill.zip`]({skill}) depuis la dernière version et placez-le de la même manière',
    upd='Le skill est mis à jour à chaque version de l’éditeur (`references/VERSION` indique la version correspondante).',
    h_lic='Licence', lic='Ce logiciel est propriétaire. Voir [LICENSE](LICENSE) pour plus de détails.'),
'it': dict(
    intro='Questo è il repository di distribuzione di **hogandoc**, un’applicazione per la modifica di forme e diagrammi. I binari precompilati per Windows / macOS / Linux sono pubblicati come GitHub Releases.',
    built='Sviluppato con Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).',
    h_shot='Screenshot', alt='Screenshot di hogandoc',
    h_feat='Funzionalità', feat='hogandoc supporta le forme basate su Microsoft Office Open XML (DrawingML). È possibile copiare forme create in Excel o Word e incollarle in hogandoc.',
    h_dl='Download', latest='Questi link puntano sempre all’ultima versione:', col_dl='Download', prev='Per le versioni precedenti consultare la [pagina Releases]({rel}).',
    h_inst='Installazione',
    win='**Windows**: Estrarre il `.zip` e avviare direttamente l’eseguibile.',
    mac='**macOS (Apple Silicon)**: Aprire il `.dmg` e trascinare l’app nella cartella Applicazioni. Se Gatekeeper la blocca al primo avvio, fare clic con il tasto destro → Apri.',
    linux='**Linux**: Rendere eseguibile l’AppImage e avviarla:',
    h_ai='Integrazione con agenti IA (skill)',
    ai1='Durante l’esecuzione, hogandoc fornisce un’API locale (REST / WebSocket) su `127.0.0.1:7420`, così agenti IA come Claude Code possono leggere e modificare il documento aperto e renderizzarlo in PNG per verificarlo (attivare «Server API locale» in «Impostazioni»; possono connettersi solo processi dello stesso computer e dello stesso utente).',
    ai2='Lo skill `hogandoc-editor-api` in [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) raccoglie tutto ciò che serve a un agente: la specifica del protocollo, il JSON Schema ed esempi di Op testati.',
    how='Installazione (una delle seguenti):',
    b1='skills CLI: `npx skills add TomoyukiNakama/hogandoc`',
    b2='Claude Code: copiare `skills/hogandoc-editor-api/` in `.claude/skills/` del progetto o in `~/.claude/skills/`',
    b3='zip: estrarre [`hogandoc-editor-api-skill.zip`]({skill}) dall’ultima versione e posizionarlo allo stesso modo',
    upd='Lo skill viene aggiornato a ogni versione dell’editor (`references/VERSION` indica la versione corrispondente).',
    h_lic='Licenza', lic='Questo software è proprietario. Vedere [LICENSE](LICENSE) per i dettagli.'),
'pt': dict(
    intro='Este é o repositório de distribuição do **hogandoc**, um aplicativo de edição de formas e diagramas. Binários pré-compilados para Windows / macOS / Linux são publicados como GitHub Releases.',
    built='Desenvolvido com Rust, [GPUI](https://github.com/zed-industries/zed/tree/main/crates/gpui), [GPUI Kit](https://github.com/longbridge/gpui-kit).',
    h_shot='Captura de tela', alt='Captura de tela do hogandoc',
    h_feat='Recursos', feat='O hogandoc oferece suporte a formas baseadas no Microsoft Office Open XML (DrawingML). Você pode copiar formas criadas no Excel ou no Word e colá-las no hogandoc.',
    h_dl='Download', latest='Estes links sempre apontam para a versão mais recente:', col_dl='Download', prev='Consulte a [página de Releases]({rel}) para versões anteriores.',
    h_inst='Instalação',
    win='**Windows**: Extraia o `.zip` e execute o arquivo executável diretamente.',
    mac='**macOS (Apple Silicon)**: Abra o `.dmg` e arraste o aplicativo para a pasta Aplicativos. Se o Gatekeeper bloqueá-lo na primeira execução, clique com o botão direito → Abrir.',
    linux='**Linux**: Torne o AppImage executável e execute-o:',
    h_ai='Integração com agentes de IA (skill)',
    ai1='Durante a execução, o hogandoc disponibiliza uma API local (REST / WebSocket) em `127.0.0.1:7420`, permitindo que agentes de IA como o Claude Code leiam e editem o documento aberto e o renderizem como PNG para verificação (ative "Servidor de API local" em "Configurações"; somente processos do mesmo computador e do mesmo usuário podem se conectar).',
    ai2='O skill `hogandoc-editor-api` em [`skills/hogandoc-editor-api/`](skills/hogandoc-editor-api/) reúne tudo de que um agente precisa: a especificação do protocolo, o JSON Schema e exemplos de Op testados.',
    how='Instale de uma das seguintes formas:',
    b1='skills CLI: `npx skills add TomoyukiNakama/hogandoc`',
    b2='Claude Code: copie `skills/hogandoc-editor-api/` para `.claude/skills/` do seu projeto ou para `~/.claude/skills/`',
    b3='zip: extraia [`hogandoc-editor-api-skill.zip`]({skill}) da versão mais recente e coloque-o da mesma forma',
    upd='O skill é atualizado a cada versão do editor (`references/VERSION` indica a versão correspondente).',
    h_lic='Licença', lic='Este software é proprietário. Consulte [LICENSE](LICENSE) para mais detalhes.'),
}

def render(code, t):
    t = {k: v.format(rel=REL, skill=DL + 'hogandoc-editor-api-skill.zip') for k, v in t.items()}
    return f"""# hogandoc

{switcher(code)}

{t['intro']}

{t['built']}

## {t['h_shot']}

![{t['alt']}](docs/images/screenshot-01.png)

## {t['h_feat']}

{t['feat']}

## {t['h_dl']}

{t['latest']}

| OS | {t['col_dl']} |
|----|----------|
| Windows (x86_64) | [zip]({DL}hogandoc-windows-x86_64.zip) |
| macOS (Apple Silicon) | [.dmg]({DL}hogandoc-macos-arm64.dmg) |
| Linux (x86_64) | [.AppImage]({DL}hogandoc-linux-x86_64.AppImage) |

{t['prev']}

## {t['h_inst']}

- {t['win']}
- {t['mac']}
- {t['linux']}
  ```bash
  chmod +x hogandoc-linux-x86_64.AppImage
  ./hogandoc-linux-x86_64.AppImage
  ```

## {t['h_ai']}

{t['ai1']}

{t['ai2']}

{t['how']}

- {t['b1']}
- {t['b2']}
- {t['b3']}

{t['upd']}

## {t['h_lic']}

{t['lic']}
Copyright (c) 2026 Tomoyuki Nakama. All rights reserved.
"""

for code, fname, _ in LANGS:
    p = ROOT / fname
    if code in T:
        p.write_text(render(code, T[code]))
    else:
        # 既存の en / ja は本文を残し、切替行だけ差し替える
        lines = p.read_text().split('\n')
        assert '|' in lines[2], (fname, lines[2])
        lines[2] = switcher(code)
        p.write_text('\n'.join(lines))
    print('wrote', fname)
