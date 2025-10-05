import math
import time
import plasma

def gradient(r, g, b, NUM_LEDS):
    for x in range(0, NUM_LEDS):
        if g < 255 and r >= 255 and b <= 3:
            g += 10
        elif g >= 255 and r > 3 and b <= 3:
            r -= 10
        elif g >= 255 and r <= 3 and b < 255:
            b += 10
        elif g >= 255 and b >= 255 and r <= 3:
            g -= 10
        elif b >= 255 and g <= 3 and r < 255:
            r += 10
    
        return [r, g, b]

NUM_LEDS = 64
EFFECT_SPEED = 10
EFFECT_SHARPNESS = 10
EFFECT_FPS = 60

led_strip = plasma.WS2812(NUM_LEDS)
led_strip.start()

period = math.pi * EFFECT_SPEED

r = 255
g = 3
b = 3

try:
    while True:
        t = time.ticks_ms() / 1000 * period
        t *= 0.5

        for x in range(0, NUM_LEDS+1):
            led_strip.clear()

            led_strip.set_rgb(x, g, b, r)
            time.sleep(10.0 / EFFECT_FPS)

            r, g, b, = gradient(r, g, b, NUM_LEDS)            

finally:
    led_strip.clear()
    led_strip.stop()
