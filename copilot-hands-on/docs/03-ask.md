# 3. 質問

Chat ビューでは、開いているプロジェクトのコードについて、GitHub Copilot に質問できる。

## 3.1 Ask

Ask を選ぶと、GitHub Copilot は、ファイルを変更せずに、コードを調べて回答する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ask-agent-narrow.png 2x">
  <img src="img/ask-agent.png" alt="Ask と Agent の違い。Ask は質問に回答し、プロジェクトのファイルを読むだけなので、ファイルは変更されない。Agent は変更を実装し、プロジェクトのファイルを読んで編集するので、ファイルが変更される">
</picture>

Ask と Agent は、入力欄の Agent のピッカーで切り替える。

![Chat ビューの入力欄で Agent のピッカーを開いた画面。Agent と Ask が表示されている](img/vscode-agent-picker.png){ width="273" }

## 3.2 プロジェクトの説明

1. Agent のピッカーで「Ask」を選ぶ
2. 次の質問を入力し、++enter++ で送信する

    ```text
    このプロジェクトの構成と、リングバッファの動作を説明して。
    ```

3. 回答を、`ring_buffer.c` のコードと照らし合わせて確認する

## 3.3 対象の指定

質問の対象にするファイルは `#` に続けてファイル名を入力して、エディタで選択したコードは `#selection` で指定する[^2]。

![Chat ビューの入力欄に「#ring」と入力し、候補に ring_buffer.c と ring_buffer.h が表示されている](img/vscode-hash.png){ width="455" }

1. `#ring` まで入力し、候補から `ring_buffer.c` を選んで、次の質問を送信する

    ```text
    #ring_buffer.c の rb_put() で、head を RB_SIZE で割った余りにしているのはなぜ？
    ```

2. エディタで `rb_get()` の本体を選択し、次の質問を送信する

    ```text
    #selection の処理を、1行ずつ説明して。
    ```

<div class="key-message" markdown>

**Ask** は、ファイルを変更せずに、コードについて回答する。質問の対象は `#` で指定し、回答はコードと照らし合わせて確認する。

</div>

[^1]: [Choose an agent harness（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/agent-harnesses)
[^2]: [Add context to chat（Visual Studio Code Docs）](https://code.visualstudio.com/docs/chat/copilot-chat-context)
