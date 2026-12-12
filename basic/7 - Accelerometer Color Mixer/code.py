"""Task Overview:
The Circuit Playground is continuously checking the values from the accelerometer. Map the accelerometer values to RGB values for the NeoPixels:
    - The accelerometer has a minimum of -9.81 and a maximum of 9.81
    - Map the values so that:
        -9.81 -> 0
        9.81  -> 255
    - The different axis of the accelerometer should control different colors on the Circuit Playground NeoPixels:
        - X -> Red
        - Y -> Green
        - Z -> Blue
"""

from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.1

while True:
    x, y, z = cpx.acceleration
    red = int((x + 9.81) / 19.62 * 255)
    green = int((y + 9.81) / 19.62 * 255)
    blue = int((z + 9.81) / 19.62 * 255)
    cpx.pixels.fill((red, green, blue))