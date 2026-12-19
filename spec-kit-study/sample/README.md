# sample

`meter-gateway/` は、GitHub Spec Kit 勉強会の資料で使った例のプロジェクトで、Spec Kit のコマンドを実行し終えた状態である。

| ファイル | 内容 |
| --- | --- |
| `meter-gateway/.specify/memory/constitution.md` | `/speckit-constitution` で作成した、プロジェクトの原則 |
| `meter-gateway/specs/001-em300-modbus-client/` | `/speckit-specify` から `/speckit-converge` までのコマンドで作成した文書 |
| `meter-gateway/src/modbus_client.h`、`modbus_client.c`、`meter-gateway/tests/` | `/speckit-implement` で作成したコードとテスト |
| `meter-gateway/docs/em300-modbus-tcp.md` | 資料のために作成した、架空の電力計 EM-300 の通信仕様書 |
| `meter-gateway/.github/skills/`、`meter-gateway/.specify/` | Spec Kit 1.5.1 の `specify init --here --force --integration copilot` で追加されたファイル |

`.github/skills/` と `.specify/` のファイルは、[github/spec-kit](https://github.com/github/spec-kit) のもので、MIT License で配布されている（`LICENSE-spec-kit`）。

```sh
cd meter-gateway
make test   # 単体テストを PC 上で実行する
```
