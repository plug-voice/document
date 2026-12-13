# 7. Markdown の HTML 化

## 7.1 Markdown と HTML の使い分け

Markdown を正本とし、AI には Markdown のまま渡し、人には HTML に変換して見せる、という使い分けが広がっている。

<picture>
  <source media="(max-width: 600px)" srcset="img/md-html-narrow.png 2x">
  <img src="img/md-html.png" alt="正本の Markdown を、AI にはそのまま渡す。人は、Markdown を変換し、CSS と JavaScript を組み込んだ HTML を読む">
</picture>

| 読み手 | 形式 | 理由 |
| --- | --- | --- |
| AI | Markdown | デザインや操作性の情報は不要。渡すと、トークンの消費が増える（3.1） |
| 人 | HTML | デザインや操作性が必要。CSS と JavaScript で整える |

<div class="supplement" markdown>

- 開発ツールの公式ドキュメントには、人向けの HTML のページとは別に、同じ内容の Markdown を提供しているものがある。VS Code や Claude Code のドキュメントは、URL の末尾に `.md` を付けると Markdown で取得できる[^1]
- Cloudflare は、同じ Web ページを、人には HTML で、AI には Markdown で返す機能を2026年2月に公開した[^2]
- Claude Code の開発チームのメンバーは2026年5月に、人が読む出力に Markdown より読みやすい HTML を使うことが、チーム内で増えていると紹介した[^3]

</div>

## 7.2 ファイルの分割

Markdown は機能ごとにファイルを分割し、AI には必要なファイルだけを読ませ、人には1つの Web サイトにまとめて見せる。

<picture>
  <source media="(max-width: 600px)" srcset="img/file-split-narrow.png 2x">
  <img src="img/file-split.png" alt="分割した Markdown のファイルのツリー。AI は目次の index.md から comm フォルダの uart.md へたどり、index.md と uart.md だけをコンテキストウィンドウに読み込む">
</picture>

| 読み手 | 読む単位 | 理由 |
| --- | --- | --- |
| AI | 必要なファイルだけ | 関係のない内容まで読み込むと、トークンが増え、情報を正確に扱えなくなる[^4] |
| 人 | 1つの Web サイト | ファイルが多いと、ファイルのままでは読みにくい |

<div class="supplement" markdown>

Anthropic は、大きくなったスキルのファイルを分割し、目次のファイルから必要なファイルだけを読ませることを勧めている[^5]。

</div>

## 7.3 MkDocs

この使い分けを実現する手段の1つが MkDocs である。

- MkDocs は、複数の Markdown ファイルを HTML に変換し、目次と検索の付いた1つの Web サイトを生成するツール[^6]
- 設定は `mkdocs.yml` の1ファイルにまとめる
- CSS と JavaScript を組み込んで、デザインや操作性を変えられる（7.6）
- 生成した Web サイトは、Markdown を知らない人でもブラウザだけで読める

## 7.4 フォルダ構成

```text
markdown-study/
├── mkdocs.yml            # 設定（サイト名、テーマ、目次）
└── docs/                 # Markdown と画像を置く
    ├── index.md
    ├── 01-ai-trends.md
    ├── …
    ├── img/
    │   └── uart-frame.png
    ├── stylesheets/
    │   └── extra.css     # デザインの指定（7.6）
    └── javascripts/
        └── extra.js      # 操作性の指定（7.6）
```

## 7.5 mkdocs.yml

```yaml
site_name: Markdown 勉強会     # サイト名
theme:
  name: material               # テーマ（見た目）
  language: ja
markdown_extensions:
  - pymdownx.superfences:      # Mermaid の表示（6章）
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
nav:                           # 左側に出る目次
  - 概要: index.md
  - 1. 最新の AI 動向: 01-ai-trends.md
```

## 7.6 CSS と JavaScript

`mkdocs.yml` に CSS と JavaScript のファイルを指定すると、生成する HTML に組み込まれる[^7]。正本の Markdown には入らない。

```yaml
extra_css:
  - stylesheets/extra.css      # デザイン（色、表、枠など）
extra_javascript:
  - javascripts/extra.js       # 操作性（画像の拡大など）
```

この資料は、表の色分けや補足の枠を CSS で、画像をクリックしたときの拡大表示を JavaScript で指定している。

## 7.7 コマンド

Python がインストールされた PC で、次のコマンドを実行する。

| コマンド | 動作 |
| --- | --- |
| `pip install mkdocs-material` | MkDocs と、テーマの Material for MkDocs をインストールする |
| `mkdocs serve` | 手元の PC でサイトをプレビューする。Markdown のファイルを保存すると表示が自動で更新される |
| `mkdocs build` | `site/` フォルダに HTML を出力する |

## 7.8 公開

`site/` フォルダの中身を Web サーバーに置けば、サイトとして公開できる[^8]。

GitHub Pages は、GitHub のリポジトリから Web サイトを公開する機能である。処理を自動実行する GitHub Actions と組み合わせると、ビルドから公開までを自動化できる[^9]。

<picture>
  <source media="(max-width: 600px)" srcset="img/publish-flow-narrow.png 2x">
  <img src="img/publish-flow.png" alt="Markdown を編集し、プルリクエストでレビューを受けてマージすると、GitHub Actions によるビルドと GitHub Pages への公開が自動で行われる">
</picture>

## おわりに

この資料も Markdown で書き、MkDocs で HTML に変換したものである。

[^1]: [Markdown and Visual Studio Code（Markdown 版）](https://code.visualstudio.com/docs/languages/markdown.md) ／ [概要（Claude Code Docs、Markdown 版）](https://code.claude.com/docs/ja/overview.md)
[^2]: [Introducing Markdown for Agents（Cloudflare Blog）](https://blog.cloudflare.com/markdown-for-agents/)
[^3]: [Using Claude Code: The unreasonable effectiveness of HTML（claude.dev Blog）](https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/)
[^4]: [Effective context engineering for AI agents（Anthropic）](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)。2025年9月の記事
[^5]: [Skill authoring best practices（Claude Docs）](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
[^6]: [MkDocs](https://www.mkdocs.org/)
[^7]: [Configuration（MkDocs）](https://www.mkdocs.org/user-guide/configuration/#extra_css)
[^8]: [Deploying your docs（MkDocs）](https://www.mkdocs.org/user-guide/deploying-your-docs/)
[^9]: [Publishing your site（Material for MkDocs）](https://squidfunk.github.io/mkdocs-material/publishing-your-site/)
