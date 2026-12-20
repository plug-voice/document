# 5. specify

specify は、作りたい機能の説明から、仕様を書いた spec.md を作成する。

## 5.1 入力と出力

`/speckit-specify` には、何を、なぜ作るかを伝え、使う技術などの実現方法は書かない[^1]。

```text
/speckit-specify 電力計 EM-300 から計測値を読み出せるようにしたい。EM-300 は Modbus TCP のサーバーで、通信仕様は docs/em300-modbus-tcp.md にある。ゲートウェイのアプリケーションが、電圧、電流、有効電力、積算電力量を読み出し、計測周期を読み書きできる Modbus TCP クライアントを追加する。EM-300 が例外応答を返したときと、応答がないときは、アプリケーションが原因を区別できるようにする。
```

<picture>
  <source media="(max-width: 600px)" srcset="img/specify-io-narrow.png 2x">
  <img src="img/specify-io.png" alt="人のプロンプト（何を、なぜ作るか）と、EM-300 の通信仕様書 docs/em300-modbus-tcp.md を、AI エージェントが /speckit-specify で読み込み、specs/001-em300-modbus-client/ に、仕様の spec.md と、仕様の書き方を確認した checklists/requirements.md を作成する">
</picture>

プロトコル仕様書などのインプットは、プロンプトにファイルのパスを書いて渡す。

## 5.2 spec.md の構成

spec.md には、機能を利用者の視点で書いたユーザーストーリーとその受け入れシナリオが書かれ、実現方法は含まれない。

<picture>
  <source media="(max-width: 600px)" srcset="img/spec-structure-narrow.png 2x">
  <img src="img/spec-structure.png" alt="spec.md の4つの節。User Scenarios & Testing は、ユーザーストーリーと受け入れシナリオで、例は「US1 計測値の読み出し（P1）」。Requirements は、機能要件で、例は「FR-004 有効電力を 1 W の分解能で、負の値を含めて読み出せる」。Success Criteria は、成功基準で、例は「SC-002 書き込んだ計測周期を読み戻すと一致する」。Assumptions は、AI エージェントが置いた前提で、例は「対象の EM-300 は1台」">
</picture>

受け入れシナリオは、Given、When、Then の形で書かれる。

```markdown
### User Story 3 - 失敗の原因の区別 (Priority: P1)

**Acceptance Scenarios**:

1. **Given** EM-300 が例外コード 0x02（範囲外のアドレス）の例外応答を返す, **When** アプリケーションが要求を送る, **Then** 「例外応答」であることと、例外コードを受け取る
```

## 5.3 確認

プロンプトに書かれていない点は、AI エージェントが前提を置いて補うので、spec.md の確認では、その前提から読む[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/spec-review-narrow.png 2x">
  <img src="img/spec-review.png" alt="プロンプトに書かれていない点について、AI エージェントは、妥当な前提を置いて Assumptions に書くか、判断を人に残して [NEEDS CLARIFICATION] の印を付ける。人は、この2か所を確認する">
</picture>

例では、応答がないと判断するまでの待ち時間が、値を決めないまま Assumptions に書かれていた。

```markdown
## Assumptions

- 無応答の待ち時間は、仕様の 200 ms に余裕を加えた固定値とし、本機能では利用者による設定を求めない。
- 自動再試行は本機能に含めない。再試行するかどうかは、失敗の原因を見てアプリケーションが判断する。
```

## 5.4 仕様案のファイル

何を、なぜ作るかの説明が長くなるときは、仕様案としてファイルにまとめ、プロンプトにはファイルのパスを書く。

```text
/speckit-specify docs/em300-client-draft.md の仕様案をもとに、仕様を作成する。
```

<picture>
  <source media="(max-width: 600px)" srcset="img/draft-file-narrow.png 2x">
  <img src="img/draft-file.png" alt="仕様案のファイル docs/em300-client-draft.md と、/speckit-specify で作成された spec.md の対応。仕様案の「やりたいこと」の3項目（電圧、電流、有効電力などを読み出す。計測周期を読み出し、変更する。例外応答と無応答を区別できる）は、ユーザーストーリーの US1 計測値の読み出し、US2 計測周期の読み出しと変更、US3 失敗原因の区別になった。「対象外」の2項目（複数台の EM-300 との同時通信、失敗したときの自動再試行）は、機能要件の FR-012 通信する EM-300 は1台、FR-011 自動で再試行しない、になった">
</picture>

## 5.5 機能の分割

大きな機能は、全体の仕様を最初に作成せず、単独で動作を確認できる機能に分けて、1つずつ specify から converge まで進める[^3]。例のドライバも、3つの機能に分けて追加できた。

<picture>
  <source media="(max-width: 600px)" srcset="img/split-narrow.png 2x">
  <img src="img/split.png" alt="例のドライバを3つの機能に分けて、1つずつ追加した結果。機能 1 は接続と切断（specs/001-em300-connect/、タスク20件）で、追加後のドライバにできることは、接続と切断。テストは9件で、すべて成功した。機能 2 は計測値の読み出し（specs/002-em300-read-measurements/、タスク26件）で、追加後は、接続と切断、計測値の読み出しができる。テストは33件で、すべて成功した。機能 3 は計測周期の読み書き（specs/003-em300-measurement-period/、タスク28件）で、追加後は、接続と切断、計測値の読み出し、計測周期の読み書きができる。テストは52件で、すべて成功した">
</picture>

2つ目以降の機能のプロンプトには、追加済みの範囲と、後の機能で追加する範囲を書く。

```text
/speckit-specify EM-300 から計測値を読み出せるようにしたい。EM-300 への接続と切断は、追加済みである。ゲートウェイのアプリケーションが、電圧、電流、有効電力、積算電力量を読み出せるようにする。EM-300 が例外応答を返したときと、応答がないときは、アプリケーションが原因を区別できるようにする。通信仕様は docs/em300-modbus-tcp.md にある。計測周期の読み書きは、この機能には含めず、後の機能で追加する。
```

<div class="key-message" markdown>

specify に、**何を、なぜ**作るかをプロンプトか仕様案のファイルで伝えると、ユーザーストーリーと受け入れシナリオを書いた spec.md が作成される。確認は AI エージェントが置いた**前提**から行い、大きな機能は、分けて**1つずつ**追加する。

</div>

[^1]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
[^2]: [specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
[^3]: [How to break a large feature into smaller specifications（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/spec-of-specs.html)
