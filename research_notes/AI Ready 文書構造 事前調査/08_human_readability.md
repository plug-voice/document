# AI-Ready な文書（Markdown 正本）と人間による閲覧の両立

調査日・確認日：2026-12-28。以下、「公表日不明」は 2026-12-28 に確認。
種別の表記：【公式機能】ツールの公式ドキュメント・公式発表（存在する機能。特定企業の採用を意味しない）、【公式見解】、【採用事例】その組織が実際に行ったと公式に述べたもの、【個人見解】、【二次情報】。
引用のうち Microsoft Tech Community の2記事とコメントは WebFetch（小型モデル経由の抜粋）で取得した。資料に引用する前にブラウザで原文を確認すること。

## 方式の全体像：世界でどのアプローチが取られているか

### Takeaway
調査結果から作った分類は5つ。A：Markdown を整形表示してそのまま読む・直す、B：Markdown から人向けの表示（静的サイト、PDF）を生成する、C：レビュー画面・コメント機能を足して読みづらさを補う、D：人向けの形式（HTML、Office）を主にして AI 向け Markdown を生成する、E：文書の中身の作り方で読みやすくする（分割、短く、平易な文章）。A〜C と E は Markdown が正本で、D は逆向き。

### Cited Findings
分類と、下の各節で確認した実例の対応（出典は各節）。

| 方式 | 正本 | もう一方の作り方 | 公式に確かめられた例 |
|---|---|---|---|
| A 整形表示で読む・編集する | Markdown | 作らない（表示だけ） | GitHub、VS Code、SharePoint・OneDrive、GitBook エディタ |
| B 静的サイト・PDF を生成 | Markdown（または AsciiDoc） | CI・ツールで自動生成 | Backstage TechDocs、GitBook Git Sync、シンプレクス（静的サイト）、豆蔵（AsciiDoc→PDF。検証） |
| C レビュー画面・コメントを足す | Markdown | 作らない | Kiro Markdown Review、OneDrive のアンカー付きコメント、GitHub のリッチ差分 |
| D 人向けを主にして Markdown を生成 | HTML または Office | 自動変換 | Cloudflare Markdown for Agents、llms.txt と .md 版、MarkItDown、DS-930 の「派生物」 |
| E 中身を読みやすく作る | Markdown | 作らない | OpenAI ExecPlan の書き方、DS-930、シンプレクスの分割 |
| （別の選択肢）人向けの出力を HTML にする | HTML | — | Anthropic の社員個人の記事 |

### Inferences
- 依頼者の問い (b)「人が慣れる必要があるのか、ツールで補うのか」には、調べた公式情報はツールで補う側（整形表示、WYSIWYG、コメント、静的サイト）を示している。「人が生の Markdown に慣れるべき」と述べた公式情報は見つからなかった。
- 依頼者の問い (c) の「人間用を別に用意する」は、手で2つ書くのではなく、1つの正本から自動生成する形で語られている。

### Gaps
- どの方式がどれだけ使われているかの独立した統計は確認できなかった。

## Q1. Microsoft SharePoint・OneDrive の Markdown 対応

### Takeaway
2026-04-21 の公式ブログで、ブラウザでの整形表示と編集（View／Edit／Split）が GA 展開中と発表された。その後 2026-10-20 と 11-17（Ignite）の公式ブログで、リッチテキスト編集（.md のまま保存）、アンカー付きコメント、同時編集が示された。Mermaid の表示は公式に確認できなかった。

### Cited Findings
- 【公式機能】"Introducing Markdown support in SharePoint and OneDrive"、2026-04-21、Arwa Tyebkhan、Microsoft OneDrive Blog。展開は "now rolling out to general availability across both consumer and commercial audiences." 表示は "Markdown files now render with modern typography, replacing the outdated styling of the previous experience." 編集は "Users can switch between View, Edit, and Split modes," / "The editing experience includes a formatting toolbar that supports headings, code blocks, links, images, and lists," — [Microsoft Community Hub](https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174)
- 【公式見解】同記事が挙げる理由：Markdown が "acting as durable AI artifacts that capture rules, preferences, and repeatable processes." / "The true value of Markdown occurs when AI apps and agents make use of the knowledge in them." / "AI in SharePoint can remember team preferences and learn skills"（記憶は Agent Assets ライブラリに .md で保存すると説明）。表・チェックボックス・リンク・コードの強調表示に対応し、版管理などは他の Microsoft 365 ファイルと同じ扱い。制限の節はない — [同上](https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174)
- 【公式機能】"OneDrive Office Hours – September 2026" の告知："Open a .md or .html file and it renders instantly in OneUp preview, fully formatted, no download and no third-party app required." / "author Markdown in a true WYSIWYG experience where you see the formatted result as you type." / "share the file and collaborate with in-line anchored comments on both file types, so feedback lands on the exact word, line, or section it refers to instead of scattering across email and chat." — [Microsoft Community Hub](https://techcommunity.microsoft.com/blog/onedriveblog/onedrive-office-hours--september-2026/4545699)
- 【公式機能】"OneDrive Just Got a Major Upgrade…"、2026-10-20（11-02 更新）："Turn Markdown files into collaborative work." / "Edit with a familiar rich-text experience" / "preserving the native .md file underneath." アンカー付きコメント、同時編集、自動保存にも触れる。Markdown 編集の提供日の明記はない — [Microsoft Community Hub](https://techcommunity.microsoft.com/blog/onedriveblog/onedrive-just-got-a-major-upgrade-new-copilot-capabilities-simpler-sharing-and-s/4565995)
- 【公式機能】"SharePoint and OneDrive at Microsoft Ignite 2026: Putting AI-powered content to work"、2026-11-17（11-20 更新）："HTML and Markdown support, built for AI-created content." / "Markdown offers rich-text editing, real-time coauthoring, and autosave while preserving the native.md file." — [Microsoft Community Hub](https://techcommunity.microsoft.com/blog/spblog/sharepoint-and-onedrive-at-microsoft-ignite-2026-putting-ai-powered-content-to-w/4535416)
- 【二次情報（Roadmap の転載）】Roadmap ID 566202："We're adding inline commenting support for Markdown files in OneDrive and SharePoint" / "Users will be able to leave comments on specific parts of a Markdown file"。転載ページの表示は In development、GA は August CY2026（公開 2026-06-17）。10月以降の公式ブログの記述と状態が食い違うので、現状は公式で要確認 — [mc.merill.net RM566202](https://mc.merill.net/message/RM566202)
- 【利用者コメント（Microsoft ではない）】Mermaid の表示：2026-05-07 "Markdown WITH mermaid support rolled out in our systems in SharePoint today (or yesterday)." "OneDrive does not render mermaid yet"。2026-11-10 "We're using SharePoint Online and Mermaid diagrams are not rendering for us." 同日 "quite a few of latest mermaid are not rendered indeed." — [記事のコメント](https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174/replies/4518163)
- 【公式機能（別機能）】SharePoint Knowledge Base（Frontier preview）の Markdown 表には "Mermaid diagram｜A code block with mermaid after the opening backticks" とある。通常の .md ファイルのビューアの仕様ではない — [Microsoft Support](https://support.microsoft.com/en-us/sharepoint/knowledge-base/create-edit-knowledge-base-manually)

### Inferences
- 社内の SharePoint・OneDrive でも、Word に近い画面で .md を読み書きし、コメントできる方向に進んでいる。ただし承認の流れや差分レビューを行う機能は、上の記事では確認できなかった（承認は GitHub 側に残る）。
- Mermaid の図を含む設計書を SharePoint で読ませる場合は、自社環境で表示を確かめる必要がある。

### Gaps
- Microsoft Learn と support.microsoft.com に、.md の表示・編集の制限をまとめた公式ページは見つからなかった。
- Mermaid の対応状況の公式な記述（通常のビューア）は確認できなかった。
- Roadmap の公式 API と Neowin の記事は 403 で取得できなかった。
- 日本のテナントでの展開状況は確認していない。

## Q2. 人が Markdown を整形表示でそのまま読み、直す方式（方式 A・C）

### Takeaway
GitHub、VS Code、Kiro、SharePoint・OneDrive は、整形表示やその上での編集・コメントを公式機能として用意している。Kiro は spec 文書に専用のレビュー画面を持つ。ただしプルリクエストの差分では、整形表示（rich diff）は閲覧用で、コメントは原文（source）側に戻る場面がある。

### Cited Findings
- 【公式機能】GitHub："Commits and pull requests that include prose documents have the ability to represent those documents with source and rendered views." 対象は Markdown、AsciiDoc など。 "This \"rich diff\" highlights the code that has been added and removed."（公表日不明） — [GitHub Docs: Working with non-code files](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files)
- 【公式の注意】同ページ：大きく複雑な文書では "GitHub can't always produce a rendered view of the changes." / "You can still use the source view to analyze and comment on changes." 埋め込み HTML を含む文書は "should always be reviewed in both the rendered and source views for completeness." — [同上](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files)
- 【公式機能】GitHub の図："You can create diagrams in Markdown using four different syntaxes: mermaid, geoJSON, topoJSON, and ASCII STL. Diagram rendering is available in GitHub Issues, GitHub Discussions, pull requests, wikis, and Markdown files." — [GitHub Docs: Creating diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams)
- 【公式機能】VS Code（ページの日付 12/15/2026）：プレビューは "toggle the visualization of the editor between the code and the preview"、横並び表示あり。さらに実験的な Markdown Editor："The Markdown Editor lets you edit rendered Markdown directly, without switching between the text editor and a separate preview." / "Markdown Editor is experimental and might change or be removed." — [VS Code Docs: Markdown](https://code.visualstudio.com/docs/languages/markdown)
- 【公式機能】VS Code 1.151（2026-12-15）："Markdown editor: Insert tables, code blocks, and Mermaid diagrams from the gutter, or edit Mermaid flowcharts directly (Experimental)." / "You can now insert a table, a code block, or a Mermaid diagram without having to remember the Markdown syntax." — [VS Code 1.151](https://code.visualstudio.com/updates/v1_151)
- 【公式機能】Kiro Specs（Page updated: December 15, 2026）："As you move through each phase, select the floating Review button on requirements, design, bugfix, or behavior documents. It opens Markdown Review, where you can comment on exact passages and send your comments to Kiro at once." モバイルでは "the spec view shows requirements.md, design.md, and tasks.md." — [Kiro Docs: Specs](https://kiro.dev/docs/specs/)
- 【公式機能】Kiro は、読んで見つけにくい要件の矛盾を AI に分析させる機能を持つ："to find issues that are hard to catch in a read-through." — [Kiro Docs: Analyze requirements](https://kiro.dev/docs/specs/analyze-requirements/)
- 【公式見解】Kiro の Quick Spec（Page updated: August 4, 2026）："For features where requirements quality is critical - compliance-sensitive domains, high-stakes systems, unfamiliar territory - a standard Feature Spec with explicit review gates is usually the better fit." — [Kiro Docs: Quick Spec](https://kiro.dev/docs/specs/quick-spec/)
- 【参考実装の思想】Spec Kit の spec-driven.md："This is supportive of a **team process**, where team-reviewed specifications are expressed and versioned, created in branches, and merged."（公表日不明）。何で読むかの指定は、このファイルには見当たらなかった — [github/spec-kit spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- 【公式見解・手引き】Anthropic "The AI-native SDLC playbook"（datePublished 2026-08-21）："For the early stages, .md files are the predominant artifact because a product owner and an agent can both read and act on the same file." / intent.md は "human readable and machine actionable" / "Once the repository exists, contributors without git experience don't need to use git directly. Instead a connector to the version-control system (e.g. GitHub) lets Claude commit markdown files on their behalf from claude.ai or Cowork." / 承認は "recorded as the merge or the closing review." これは顧客支援をもとにした推奨で、特定企業の採用実績の報告ではない — [claude.com](https://claude.com/resources/articles/the-ai-native-sdlc-playbook)（claude.com/blog/the-ai-native-sdlc-playbook から転送される）

### Inferences
- 方式 A では正本が1つのままなので、食い違いが起きない。代わりに、表のセル結合などは Markdown の記法で表せない（Q3 の豆蔵の比較）。
- 非エンジニアは、GitHub の画面、SharePoint のリッチテキスト編集、AI 経由のコミットのいずれかで参加できる、という手段が公式に示されている。ただし複数社の手段を1つの確立した運用として書くことはできない。

### Gaps
- GitHub の整形表示の差分に直接コメントできる公式機能は確認できなかった。検索で見つかったのは第三者のブラウザ拡張機能だった。
- 顧客・品質保証部門が Markdown のプルリクエストを承認している企業の公式事例は確認できなかった。

## Q3. Markdown（テキスト正本）から静的サイトや PDF を生成する方式（方式 B）

### Takeaway
Backstage TechDocs と GitBook は「コードと同じ場所の Markdown から Web サイトを作る」機能を公式に提供する。日本では、シンプレクスが仕様書の Markdown を静的サイトで公開した事例を、豆蔵がテキスト正本（AsciiDoc）から PDF を生成する検証を公開している。

### Cited Findings
- 【公式機能】"TechDocs is Spotify's homegrown docs-like-code solution built directly into Backstage. Engineers write their documentation in Markdown files which live together with their code - and with little configuration get a nice-looking doc site in Backstage."（公表日不明） — [Backstage TechDocs](https://backstage.io/docs/features/techdocs/)
- 【公式機能】GitBook Git Sync："Git Sync allows technical teams to sync GitHub or GitLab repositories with GitBook and turn a repo of Markdown files into beautiful, user-friendly docs. Edit directly in GitBook's powerful editor while keeping content synchronized with your codebase"（双方向同期。公表日不明） — [GitBook Docs: Git Sync](https://gitbook.com/docs/docs-as-code/git-sync)
- 【採用事例】シンプレクス エンジニア公式note「AIエージェントでExcel仕様書をMarkdown化するために工夫したこと」2026-06-08（半年より前。続報は確認していない）。目的は「まずAIと人間の両方が参照しやすい仕様書の土台が必要です。」正本は「Gitで差分確認できるMarkdown正本」。成果は「作成したMarkdownを静的サイトとして公開し、仕様書をWebページとして参照しやすくできた」。サイト生成ツール名は書かれていない。巨大な表は「そのままMarkdownの巨大表にすると、Gitで差分は追えても、人間には読みづらくなります。」ので意味の単位に分割。「図形が主役のシートは、Markdown正本にしない判断も入れました。必要に応じてExcelからPDF化し、PNGに変換してMarkdownから参照する」 — [note](https://note.com/simplex_engineer/n/n83b3801a7ece)
- 【検証記事（採用事例ではない）】豆蔵デベロッパーサイト、2026-12-21（URL の日付）。Excel 設計書を AsciiDoc の初稿に変換し、asciidoctor-pdf で PDF も出力。Markdown を選ばなかった理由の比較表：結合セルは Markdown「標準記法になくHTMLタグ混在が必要」、AsciiDoc「2+| や .3+| の標準記法で表現可能」。印刷・PDF は Markdown「CSS調整が必要で体裁が崩れやすい」、AsciiDoc「asciidoctor-pdf で目次・表紙付き印刷が可能」。「「LLMのコンテキスト」と「A4印刷にも使えるテキスト正本」を兼ねて管理し直すなら、結合セルを標準記法で表現できるAsciiDocが適しています。」「そのまま正本にできる品質ではない」（人手の確認・修正が前提）。変換スクリプトは非公開の検証用 — [豆蔵](https://developer.mamezou-tech.com/blogs/2026/12/21/vllm_docling_excel_to_asciidoc/)
- 【個人・企業ブログの意見】エディアンドエー系の記事（eda-inc.jp、2025-07-07。半年より古い）：「Markdown形式のドキュメントの欠点は、ソース単体では装飾がなく読みづらいことです。…プレビューのための環境を毎回整えるのは大変で、とくに非エンジニアのメンバーにとっては負担が大きい場合もあるでしょう。」対処として静的サイト化（HonKit、MkDocs、mdBook、Docsify）を挙げる — [eda-inc.jp](https://eda-inc.jp/post-10359/)

### Inferences
- 豆蔵の記事は「正本は Markdown」という本資料の前提への反対材料になる（結合セルと印刷が必要なら AsciiDoc、という判断）。
- 納品物・承認用の PDF が必要な現場では、生成した PDF は派生物で、直すのは正本側、という扱いになる（DS-930 の考え方。Q4）。

### Gaps
- AI に読ませる設計書について、承認用の PDF・Word を Markdown から生成して納品していると公式に述べた企業事例は確認できなかった。
- JCB の記事（[tech.jcblab.jp](https://tech.jcblab.jp/entry/2025/12/05/090000)）とアジアクエストの記事（[techblog.asia-quest.jp](https://techblog.asia-quest.jp/202605/excel-to-markdown-detailed-design-with-githubcopilot)）には、人が何で閲覧するかの具体的な記述は見つからなかった（JCB は「可読性の高いドキュメント」を目的に挙げ、生成物を作業者が確認してレビューに移る、とする）。
- Pandoc、Typst、Sphinx を使う企業の公式事例は調べきれていない。

## Q4. 人向けの文書・サイトを正本にし、AI 用の Markdown を生成する方式（方式 D）

### Takeaway
公開ドキュメントサイトでは、HTML を人に見せ、同じ内容の Markdown 版を AI 向けに自動生成する方式が広く提供されている。DS-930 は Office を正本にする場合の「派生物」の管理条件を示す。MarkItDown は、変換結果は人が読む用途の高忠実変換ではないと明記する。

### Cited Findings
- 【公式機能・自社採用】Cloudflare "Introducing Markdown for Agents"、2026-02-12（半年より古い）："Cloudflare's network now supports real-time content conversion at the source … using content negotiation headers." クライアントは `Accept: text/markdown` を送る。自社のブログは "takes 16,180 tokens in HTML and 3,150 tokens when converted to markdown." "We already see some of the most popular coding agents today – like Claude Code and OpenCode – send these accept headers" — [Cloudflare Blog](https://blog.cloudflare.com/markdown-for-agents/)
- 【提案仕様】llms.txt v2.1（date-modified 2026-11-28）："We also propose providing a clean markdown version of each page that agents might need." / "llms.txt markdown is human and LLM readable" / "thousands of sites publish an llms.txt file" / "The AI labs themselves publish llms.txt files for their own developer docs: OpenAI, Anthropic, and Gemini." — [llmstxt.org](https://llmstxt.org/index.md)
- 【実例（2026-12-28 に画面の表示で確認）】GitHub Docs のページに "Copy markdown ／ Use with any LLM ／ View as Markdown" の操作がある — [GitHub Docs](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files)。Backstage は "Markdown versions of these pages are available by appending .md to the page URL." — [Backstage](https://backstage.io/docs/features/techdocs/)。GitBook も同様の注記 — [GitBook](https://gitbook.com/docs/docs-as-code/git-sync)。Kiro Docs にも "View as Markdown" — [Kiro](https://kiro.dev/docs/specs/analyze-requirements/)
- 【公式の説明】MarkItDown（Microsoft の GitHub）："While the output is often reasonably presentable and human-friendly, it is meant to be consumed by text analysis tools -- and may not be the best option for high-fidelity document conversions for human consumption." — [microsoft/markitdown](https://github.com/microsoft/markitdown)
- 【公式見解】DS-930（2026-12-17）1.7.3（p.41〜42）："AI-Ready は、特定のファイル形式を指すものではない。"「企画・業務要件等の人間による理解・合意形成が中心となる文書は Office 文書で、詳細設計・設計判断（ADR）・AI エージェント設定ファイル等の差分管理・レビュー・機械的な検証が重要となる文書は Markdown 等で作成することが考えられる。」「いずれの形式を用いる場合も、同一の情報についての正本は一つとする（Single Source of Truth）。Office 文書を正本とし、AI に読み取らせるための Markdown・CSV・JSON 等を派生物として作成する場合は、変換元、版、確認者及び原本との対応関係を管理し、派生物を手作業で修正して正本と食い違わせないことが望ましい。同じ内容を複数の文書で手作業により二重に管理することは避ける。」 — [DS-930 PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)

### Inferences
- 公開ドキュメントの「HTML が主、.md は自動生成」は、社内の仕様書で「Office を正本にする」こととは別の話（元がもともと構造化されたソース）。同じ方式の採用例として並べないほうがよい。
- 本資料の前提（正本は Markdown）では、DS-930 の「派生物」の条件は向きを逆にして使える（Markdown から作った HTML・PDF を手で直さない）。これは本資料の整理であり、DS-930 が述べているのは Office 正本の場合。
- DS-930 は、合意形成が中心の文書は Office、差分管理が重要な文書は Markdown という併用を例示している。「すべて Markdown」は DS-930 の主張ではない。

### Gaps
- Docling の「人向けか AI 向けか」の公式説明は確認していない。
- Office を正本にして Markdown を生成する運用の公式な企業事例は、本調査の対象外（前提で扱わない）。

## Q5. 人用と AI 用の2文書に書き分けることを、勧める・戒める情報

### Takeaway
同じ内容を手で二重管理することは DS-930 が避けるべきとし、ベンダーブログも食い違いを指摘する。一方、AGENTS.md は「README は人向け、AGENTS.md はエージェント向け」と、内容の違う別ファイルを勧めている。「人に良い文書が AI にも良い」には反対意見もある。

### Cited Findings
- 【公式見解】DS-930 1.7.3："同じ内容を複数の文書で手作業により二重に管理することは避ける。" さらに "AI-Ready 原則は、人間にとっても理解しやすい成果物の条件でもある。担当者の異動後も、他の職員・受託者が設計の意図を理解し、改修できるよう、設計判断の理由を ADR 等に人間が読める形で残す。" — [DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)
- 【公式見解（補完する別ファイル）】AGENTS.md："README.md files are for humans: quick starts, project descriptions, and contribution guidelines." / "AGENTS.md complements this by containing the extra, sometimes detailed context coding agents need: build steps, tests, and conventions that might clutter a README or aren't relevant to human contributors." — [agents.md](https://agents.md/)
- 【ベンダーの意見】Fern（Nathan Lian、2026-03-24。半年より古い。自社製品の宣伝を含む）："Maintaining separate documentation for human developers and AI agents creates unnecessary duplication and drift." — [buildwithfern.com](https://buildwithfern.com/post/prepare-apis-documentation-ai-agent-consumption)
- 【反対意見（二次引用・ベンダーブログ）】GitBook のブログが引く MongoDB の Dachary Carey（State of Docs Report 2026）："Good for humans is not good for agents. Tokens are expensive and context is a public good. Agents need the smallest possible unit of docs that will help them complete their task." 報告書の原文は確認できなかった — [GitBook Blog](https://www.gitbook.com/blog/best-ai-documentation-tools)
- 【採用事例】OpenAI "Harness engineering"（2026-02-11。半年より古い）：エージェント向けに最適化した例。"Because the repository is entirely agent-generated, it's optimized first for Codex's legibility." / "Knowledge that lives in Google Docs, chat threads, or people's heads are not accessible to the system." / "Humans may review pull requests, but aren't required to." — [openai.com](https://openai.com/index/harness-engineering/)

### Inferences
- 「別に書く」が許されるのは、読み手ごとに内容が違う場合（README と AGENTS.md）。戒められているのは、同じ内容の手作業の複製。

### Gaps
- 「人向けと AI 向けに同じ内容を書き分けるべき」と勧める大手の公式文書は確認できなかった。
- 書き分けと一本化の効果を比べた研究は確認できなかった。

## Q6. AI-Ready な文書（spec など）が人に読みづらいという指摘（反証）と対処

### Takeaway
仕様駆動開発の spec については、量が多く冗長でレビューが大変という指摘が複数ある（いずれも2025年秋で、ツールはその後変わっている可能性がある）。2026年5月には、Claude Code チームの社員が、長い Markdown は読まれないので HTML を使う、と個人の意見を公開した。

### Cited Findings
- 【個人の評価】Birgitta Böckeler、martinfowler.com、2025-10-15（半年より古く、当時の版）："spec-kit created a LOT of markdown files for me to review. They were repetitive, both with each other, and with the code that already existed." / "Overall they were just very verbose and tedious to review." / "Kiro also was way too verbose for the small bug I was asking it to fix." / "To be honest, I'd rather review code than all these markdown files. An effective SDD tool would have to provide a very good spec review experience." — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- 【公式見解（Thoughtworks）】Technology Radar "Spec-driven development"（Assess、2025-11-05。現行版の Radar には載っていない）："some generate lengthy spec files that are hard to review, and when they produce PRDs or user stories, it's sometimes unclear who their intended user is." — [Thoughtworks](https://www.thoughtworks.com/radar/techniques/spec-driven-development)
- 【企業ブログの意見】marmelab、2025-11-12："SDD produces too much text, especially in the design phase. Developers spend most of their time reading long Markdown files, hunting for basic mistakes hidden in overly verbose, expert-sounding prose." / "review time doubles."（仕様内のコードと実装の二重レビュー）。spec-kit の例で "8 files and 1,300 lines of text" — [marmelab](https://marmelab.com/blog/2025/11/12/spec-driven-development-waterfall-strikes-back.html)
- 【個人の意見（Anthropic 社員。記事末尾に "expresses his personal opinions" とある）】Thariq Shihipar "Using Claude Code: The unreasonable effectiveness of HTML"、claude.dev、2026-05-20（半年より少し古い）："I find it difficult to read a Markdown file of more than a hundred lines" / "I tend to not actually read more than a 100-line Markdown file, and I certainly am not able to get anyone else in my organization to read it." / "Markdown files are fairly hard to share since most browsers do not render them natively well." / "The chance of someone actually reading your spec, report, or PR writeup is much higher if it's in HTML." 同記事は "I also am increasingly not editing these files myself" を前提にしている。欠点はトークン増（"While Markdown often uses fewer tokens, …"） — [claude.dev](https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/)
- 【対処：書き方】OpenAI Cookbook の ExecPlan（2025-10。ページは "archived recipe is read-only" と表示）：読み手は "a complete beginner to this repository"。"Write in plain prose. Prefer sentences over lists. Avoid checklists, tables, and long enumerations unless brevity would obscure meaning." / "Acceptance should be phrased as behavior a human can verify" — [OpenAI Cookbook](https://developers.openai.com/cookbook/articles/codex_exec_plans)
- 【対処：分割】シンプレクスは100列以上の一覧を意味の単位に分解し「読み方ガイド」も置いた — [note](https://note.com/simplex_engineer/n/n83b3801a7ece)
- 【対処：詳細を別ファイルへ】Spec Kit の spec-driven.md：テンプレートの指示で "This implementation plan should remain high-level and readable." 複雑な部分は別ファイルに出し "keeping the main document navigable." — [github/spec-kit](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- 【公式見解】DS-930：確認の負担について、人間による確認が形式的になりやすいので、"人間が確認すべき事項をあらかじめ明確に定め" る（人が全部を読むのではなく確認事項を絞る） — [DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)

### Inferences
- 読みづらさは2種類に分けられる（本資料の整理）：(1) 記号のままの表示（整形表示・静的サイトで解消）、(2) 量と冗長さ（表示を変えても解消しない。短く書く、分割する、確認事項を絞る）。
- ExecPlan の「表を避けて文章で」は、表を構造化の手段とする他の方針と向きが違う。異なる企業の手法をまとめて1つの書き方にしないこと。

### Gaps
- 要件 ID が多いこと、Mermaid のコードが読めないこと、Markdown の長い表の差分が読みにくいことを直接述べた一次情報は、上記以外に確認できなかった。
- HTML 化への反論（HTML は差分が読みにくい等）は二次情報でしか見つからず、原文を取得できなかったので、事実として採用しない。
- 要約を AI に生成させて人が読む方式を公式に勧める情報は確認できなかった。
- 上の批判の後、各ツールでレビュー負担がどれだけ下がったかを測った情報は確認できなかった。

## 依頼者向け資料に使う場合の要点（調査者の整理）

### Takeaway
公式に確かめられる範囲では、「正本は Markdown のまま、人は整形表示・サイト・コメント機能で読む」が基本で、正本を2つにしない。読みづらさのうち量と冗長さは、ツールでは解消しない。

### Cited Findings
- 表示の手段：[GitHub](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files)、[VS Code](https://code.visualstudio.com/docs/languages/markdown)、[SharePoint・OneDrive](https://techcommunity.microsoft.com/blog/onedriveblog/onedrive-just-got-a-major-upgrade-new-copilot-capabilities-simpler-sharing-and-s/4565995)、[Backstage TechDocs](https://backstage.io/docs/features/techdocs/)
- 正本を1つにする：[DS-930 1.7.3](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)
- 量と冗長さの指摘：[Fowler/Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)、[Thoughtworks](https://www.thoughtworks.com/radar/techniques/spec-driven-development)

### Inferences
- 依頼者の環境では、書く・差分レビュー・承認は GitHub、非開発者の閲覧・コメントは静的サイトか SharePoint、という組み合わせが考えられる。ただし、GitHub の .md を SharePoint に写すと複製になるので、この組み合わせを採用事例として確認したものはない。提案として書く場合はそのことを明記する。

### Gaps
- GitHub の正本を SharePoint に自動で公開して読ませる公式の手順や事例は、調べていない／確認できていない。
