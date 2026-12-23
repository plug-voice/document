#ifndef ADC_REG_H
#define ADC_REG_H

#include <stdint.h>

typedef struct {
    volatile uint32_t CR;    /* 制御 */
    volatile uint32_t SR;    /* 状態 */
    volatile uint32_t DR;    /* 変換結果 */
} adc_reg_t;

extern adc_reg_t *const ADC0;

#define ADC_CR_START   (1u << 0)
#define ADC_CR_IRQ_EN  (1u << 1)
#define ADC_SR_DONE    (1u << 0)

void adc_hal_init(uint32_t clock_hz);
uint32_t adc_hal_clock_div(uint32_t clock_hz);
void adc_hal_clear(void);
uint32_t adc_hal_is_done(adc_reg_t *reg);

#endif
