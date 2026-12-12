"""Task Overview:
Whenever the light detected by the Circuit Playground Express drops below a certain threshold:
    - The NeoPixels light up.

Whenever the light detected rises above a certain threshold:
    - The NeoPixels turn off.
You may choose the threshold value so that the program works in an expected way.
"""

from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.1

threshold = 50

while True:
    light = cpx.light
    print(light)

    if light < threshold:
        cpx.pixels.fill((255, 255, 0))

    else:
        cpx.pixels.fill((0, 0, 0))