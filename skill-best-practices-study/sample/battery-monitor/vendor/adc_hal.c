#include "adc_reg.h"

#define ADC_CLOCK_MAX_HZ  14000000u

uint32_t adc_hal_clock_div(uint32_t clock_hz)
{
    uint32_t div = 0;
    uint32_t i;

    div = 1u;
    for (i = 0; i < 4u; i++) {
        if (clock_hz / div <= ADC_CLOCK_MAX_HZ) {
            break;
        }
        div <<= 1;
    }
    return div;
}

void adc_hal_init(uint32_t clock_hz)
{
    uint32_t div = adc_hal_clock_div(clock_hz);
    uint32_t cr = 0;

    cr = (div << 8);
    ADC0->CR = cr;
}

void adc_hal_clear(void)
{
    uint32_t tmp;

    tmp = ADC0->SR;
    tmp = ADC0->DR;
}

uint32_t adc_hal_is_done(adc_reg_t *reg)
{
    uint32_t sr = reg->SR;

    return (sr & ADC_SR_DONE) != 0u;
}
