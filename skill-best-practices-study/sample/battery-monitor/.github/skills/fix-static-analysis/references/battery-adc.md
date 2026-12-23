# ADC の制約（src/battery.c）

- `battery_adc_isr` は 5 µs 以内に終える。同じ優先度の通信の割り込みが待たされるため、ループと関数の呼び出しを追加しない
