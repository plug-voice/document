# 5. specify

specify は、作りたい機能の説明から、仕様の文書である spec.md を作成する。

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

spec.md には、利用者から見た機能の単位であるユーザーストーリーと、その受け入れの条件が、実現方法を含まない形で書かれる。

<picture>
  <source media="(max-width: 600px)" srcset="img/spec-structure-narrow.png 2x">
  <img src="img/spec-structure.png" alt="spec.md の4つの節。User Scenarios & Testing は、ユーザーストーリーと受け入れシナリオで、例は「US1 計測値の読み出し（P1）」。Requirements は、機能要件で、例は「FR-004 有効電力を 1 W の分解能で、負の値を含めて読み出せる」。Success Criteria は、成功基準で、例は「SC-002 書き込んだ計測周期を読み戻すと一致する」。Assumptions は、AI エージェントが置いた前提で、例は「対象の EM-300 は1台」">
</picture>

受け入れの条件は、Given、When、Then の形で書かれる。

```markdown
### User Story 3 - 失敗の原因の区別 (Priority: P1)

**Acceptance Scenarios**:

1. **Given** EM-300 が例外コード 0x02（範囲外のアドレス）の例外応答を返す, **When** アプリケーションが要求を送る, **Then** 「例外応答」であることと、例外コードを受け取る
```

## 5.3 確認

プロンプトに書かれていない点は、AI エージェントが前提を置いて補うので、spec.md の確認では、その前提から読む[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/spec-review-narrow.png 2x">
  <img src="img/spec-review.png" alt="プロンプトに書かれていない点について、AI エージェントは、妥当な前提を置いて Assumptions に書くか、判断を人に残して [NEEDS CLARIFICATION] の印を付ける。印は最大3つである。人は、この2か所を確認する">
</picture>

例では、応答がないと判断するまでの待ち時間が、具体的な値のないまま、前提に置かれていた。

```markdown
## Assumptions

- 無応答の待ち時間は、仕様の 200 ms に余裕を加えた固定値とし、本機能では利用者による設定を求めない。
- 自動再試行は本機能に含めない。再試行するかどうかは、失敗の原因を見てアプリケーションが判断する。
```

<div class="key-message" markdown>

specify に**何を、なぜ**作るかを伝えると、ユーザーストーリーと受け入れの条件を書いた spec.md が作成される。確認は、AI エージェントが置いた**前提**から行う。

</div>

[^1]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
[^2]: 前提の置き方と、印の数の上限は、[specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)による
