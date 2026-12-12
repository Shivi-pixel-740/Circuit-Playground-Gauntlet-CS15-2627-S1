"""Task Overview:
Create a reaction game that can be played with 2 players. One player will be "Red" and the other "Blue". Red will have the Button A and Blue will have Button B. When the NeoPixels all turn white, the player who presses their button first wins. If a player presses early, they lose. The events in the game should carry out as below:
    - At the start of the game, NeoPixels 0-4 will be red and NeoPixels 5-9 should be blue.
    - The game should wait for a random number of seconds and then turn the NeoPixels all white (do not use sleep as it will not catch if someone pressed early)
    - If someone pressed early, they lose and their opponent wins.
    - If nobody pressed early, the person who pressed first after the lights turned white wins.
    - Display the color of the winner on all the NeoPixels
    - Include a sound when showing the winner.
"""

from adafruit_circuitplayground.express import cpx
import time
import random
cpx.pixels.brightness = 0.1

def show_start():
    for i in range(5):
        cpx.pixels[i] = (255, 0, 0)

    for i in range(5, 10):
        cpx.pixels[i] = (0, 0, 255)

while True:
    show_start()

    wait_time = random.uniform(2, 5)
    start_time = time.monotonic()

    early_press = False

    winner = None

    while time.monotonic() - start_time < wait_time:
        if cpx.button_a:
            winner = "Blue"
            early_press = True
            break

        if cpx.button_b:
            winner = "Red"
            early_press = True
            break


    if not early_press:
        cpx.pixels.fill((255, 255, 255))
        signal_time = time.monotonic()

        while winner is None:
            if cpx.button_a:
                winner = "Red"

            elif cpx.button_b:
                winner = "Blue"

    if winner == "Red":
        cpx.pixels.fill((255, 0, 0))
        cpx.play_tone(440, 0.5)

    elif winner == "Blue":
        cpx.pixels.fill((0, 0, 255))
        cpx.play_tone(660, 0.5)

        while cpx.button_a or cpx.button_b:
            pass