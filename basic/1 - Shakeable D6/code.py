"""Task Overview:
Whenever user shakes the Circuit Playground Express:
    - A random integer is chosen between 1-6.
    - The Circuit Playground Express lights up that many NeoPixels in a color of your choice.
"""

from adafruit_circuitplayground.express import cpx
import random
cpx.pixels.brightness = 0.1

while True:
    if cpx.shake():
        print("You shook the dice!")
        number = random.randint(1, 6)
        print(number)
        colors = [
            (255, 0, 0),       # Red
            (0, 0, 255),       # Blue
            (0, 255, 0),       # Green
            (255, 255, 0),     # Yellow
            (128, 0, 255),     # Purple
            (255, 255, 255)    # White
        ]

        color = colors[number - 1]

        cpx.pixels.fill((0, 0, 0))

        for i in range(number):
            cpx.pixels[i] = color