"""Task Overview:
Whenever user touches a capacitive touch pad:
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
"""

from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.1
lights = [False] * 10

def toggle_lights(pixels):
    for pixel in pixels:
        lights[pixel] = not lights[pixel]

        if lights[pixel]:
            cpx.pixels[pixel] = (0, 255, 255)
        else:
            cpx.pixels[pixel] = (0, 0, 0)

previous_touches = [False] * 7

while True:
    if cpx.touch_A1 and not previous_touches[0]:
        toggle_lights([5, 6])

    previous_touches[0] = cpx.touch_A1

    if cpx.touch_A2 and not previous_touches[1]:
        toggle_lights([7, 8])
    previous_touches[1] = cpx.touch_A2

    if cpx.touch_A3 and not previous_touches[2]:
        toggle_lights([9])
    previous_touches[2] = cpx.touch_A3

    if cpx.touch_A4 and not previous_touches[3]:
        toggle_lights([0])
    previous_touches[3] = cpx.touch_A4

    if cpx.touch_A5 and not previous_touches[4]:
        toggle_lights([1, 2])
    previous_touches[4] = cpx.touch_A5

    if cpx.touch_A6 and not previous_touches[5]:
        toggle_lights([3])
    previous_touches[5] = cpx.touch_A6

    if cpx.touch_A7 and not previous_touches[6]:
        toggle_lights([4])
    previous_touches[6] = cpx.touch_A7