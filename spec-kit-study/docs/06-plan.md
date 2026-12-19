# 6. plan

plan は、spec.md に実現方法の指定を加えて、設計の文書を作成する。

## 6.1 入力と出力

`/speckit-plan` には、使う技術や、既存のコードのどこに実装するかなど、実現方法を伝える[^1]。

```text
/speckit-plan 既存の tcp_port.h の抽象層の上に、src/modbus_client.h と src/modbus_client.c として実装する。フレームの組み立てと解析は、通信をしない関数に分ける。単体テストは tests/ に書き、tcp_port.h のスタブを使って、EM-300 なしで PC 上で実行する。
```

<picture>
  <source media="(max-width: 600px)" srcset="img/plan-io-narrow.png 2x">
  <img src="img/plan-io.png" alt="人のプロンプト（実現方法）、spec.md、constitution.md、既存のコード（src/tcp_port.h、Makefile など）を、AI エージェントが /speckit-plan で読み込み、specs/001-em300-modbus-client/ に、plan.md、research.md、data-model.md、contracts/、quickstart.md を作成する">
</picture>

## 6.2 作成される文書

plan は、plan.md を含む5つのファイルを作成し、設計の判断と、その理由も文書に残す。

<picture>
  <source media="(max-width: 600px)" srcset="img/plan-files-narrow.png 2x">
  <img src="img/plan-files.png" alt="specs/001-em300-modbus-client/ に作成されるファイル。plan.md は、技術的な前提とファイル構成。research.md は、設計の判断と、その理由。data-model.md は、構造体と値の定義。contracts/modbus_client_api.md は、公開する関数の仕様。quickstart.md は、動作確認の手順">
</picture>

## 6.3 Constitution Check

plan.md の Constitution Check の節には、計画が constitution の原則に違反していないかどうかを、原則ごとに確認した結果が書かれる[^2]。

| 原則 | 判定 | 根拠 |
| --- | --- | --- |
| I. C11 と警告のエラー扱い | 合格 | 既存 `CFLAGS` をそのまま使う。新しいコードも警告なしでビルドする |
| II. 動的メモリを使わない | 合格 | クライアントは呼び出し側が確保した構造体を使い、バッファは固定長配列 |
| III. エラーは戻り値で返す | 合格 | 全公開関数が `mb_result_t` を返し、NULL などの引数を検査する |
| IV. OS 依存は抽象層の裏 | 合格 | `modbus_client.c` は `tcp_port.h` だけを include し、ソケット API を直接使わない |
| V. コメントと文書は日本語 | 合格 | コメント、文書とも日本語 |

原則に違反する計画は、その理由を plan.md に書かないかぎり、エラーになる[^2]。

## 6.4 確認

plan の確認では、設計が、既存のアーキテクチャ、依存関係、テストの方法を再利用しているかどうかを見る[^3]。例では、AI エージェントが、仕様からは決まらなかった3点を報告し、人が判断した。

<picture>
  <source media="(max-width: 600px)" srcset="img/plan-review-narrow.png 2x">
  <img src="img/plan-review.png" alt="AI エージェントが報告した3点と、人の判断。無応答の後に遅れて届く応答を、読み捨てるか、接続を閉じるか、に対しては、接続を閉じる。接続の待ち時間（仮に 3000 ms とした）に対しては、仮の値のまま進める。仕様に分類のない送受信エラーの扱い（切断に含めた）に対しては、切断に含める">
</picture>

<div class="key-message" markdown>

plan には、**実現方法**を伝える。作成された設計は、constitution の原則と、**既存のコードの設計**に沿っているかどうかを確認する。

</div>

[^1]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
[^2]: [plan のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)
[^3]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
