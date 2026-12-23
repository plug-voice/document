# 逸脱の記録

1. 指摘された行の直前に、`/* cppcheck-suppress <指摘のID> */` を書く
2. `docs/deviations.md` の表の最後に、1行を追加する。番号は、最後の番号の次にする

## 例

指摘：`src/battery.c:53 [style] variableScope`

コード：

```c
/* cppcheck-suppress variableScope */
uint16_t threshold;
```

`docs/deviations.md`：

```markdown
| D-001 | src/battery.c | battery_mv_to_percent | variableScope | 変数は関数の先頭で宣言する決まりのため | 2026-10-05 |
```
