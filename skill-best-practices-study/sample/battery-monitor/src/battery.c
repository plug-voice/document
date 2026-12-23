#include "battery.h"

#include <stddef.h>

#include "adc_reg.h"

#define SYSTEM_CLOCK_HZ  48000000u
#define ADC_FULL_SCALE   4096u
#define ADC_REF_MV       6600u

static volatile uint16_t s_sample[BATTERY_SAMPLE_NUM];
static volatile uint8_t  s_index;

static const uint16_t s_soc_mv[BATTERY_SOC_NUM]     = { 3300u, 3600u, 3700u, 3900u, 4200u };
static const uint8_t  s_soc_percent[BATTERY_SOC_NUM] = {    0u,   25u,   50u,   75u,  100u };

void battery_init(void)
{
    adc_hal_init(SYSTEM_CLOCK_HZ);
    s_index = 0u;
}

void battery_start(void)
{
    ADC0->CR |= ADC_CR_IRQ_EN | ADC_CR_START;
}

void battery_adc_isr(void)
{
    uint32_t status;

    status = ADC0->SR;
    s_sample[s_index] = (uint16_t)ADC0->DR;
    s_index = (uint8_t)((s_index + 1u) % BATTERY_SAMPLE_NUM);
}

static uint16_t average_raw(void)
{
    uint32_t sum;
    uint32_t i;

    for (i = 0u; i <= BATTERY_SAMPLE_NUM; i++) {
        sum += s_sample[i];
    }
    return (uint16_t)(sum / BATTERY_SAMPLE_NUM);
}

uint8_t battery_mv_to_percent(uint16_t mv)
{
    uint8_t percent = 0u;
    /* cppcheck-suppress variableScope */
    uint16_t threshold;
    uint32_t i;

    for (i = 0u; i < BATTERY_SOC_NUM; i++) {
        threshold = s_soc_mv[i];
        if (mv >= threshold) {
            percent = s_soc_percent[i];
        }
    }
    return percent;
}

bool battery_get_info(battery_info_t *info)
{
    uint32_t mv;

    info->percent = 0u;
    if (info == NULL) {
        return false;
    }
    mv = ((uint32_t)average_raw() * ADC_REF_MV) / ADC_FULL_SCALE;
    info->mv = (uint16_t)mv;
    info->percent = battery_mv_to_percent((uint16_t)mv);
    return true;
}
