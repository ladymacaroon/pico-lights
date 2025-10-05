import math
import time

import plasma

"""
Use multiple overlapping, phase-shifted sine waves to create a sparkly effect.
"""

NUM_LEDS = 64
EFFECT_SPEED = 10
EFFECT_SHARPNESS = 10
EFFECT_FPS = 60

led_strip = plasma.WS2812(NUM_LEDS)
led_strip.start()

period = math.pi * EFFECT_SPEED

r = 250
g = 0
b = 0

try:
    while True:
        t = time.ticks_ms() / 1000 * period
        t *= 0.5

        for x in range(0, NUM_LEDS+1):
            led_strip.clear()

            r -= x * 10
            g += x * 10
            b += x * 10

            led_strip.set_rgb(x, g, r, b)
            time.sleep(10.0 / EFFECT_FPS)
finally:
    led_strip.clear()
    led_strip.stop()
