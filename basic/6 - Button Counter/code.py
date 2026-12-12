"""Task Overview:
Whenever the user presses Button A:
    - Increase the count by 1
Whenever the user presses Button B:
    - Decrease the count by 1
While the count is positive, the count should be represented with:
    - A yellow neopixel lit up in the ones place value
    - A red neopixel lit up in the tens place value
    - A blue neopixel lit up in the hundreds place value
    - If there is overlap, the color should appear as expected when those colors are mixed (ie: red and yellow make orange, blue and red make purple, blue and yellow make green, all 3 should make white in this case)
Do not allow the count to be negative
"""

from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.1

count = 0

previous_a = False
previous_b = False

while True:
    if cpx.button_a and not previous_a:
        count = count + 1

    if cpx.button_b and not previous_b:
        if count > 0:
            count = count - 1

    previous_a = cpx.button_a
    previous_b = cpx.button_b


    cpx.pixels.fill((0, 0, 0))
    ones = count % 10
    tens = (count // 10) % 10
    hundreds = (count // 100) % 10

    if ones > 0 and tens > 0 and hundreds > 0:
        color = (255, 255, 255)

    elif ones > 0 and tens > 0:
        color = (255, 128, 0)

    elif tens > 0 and hundreds > 0:
        color = (128, 0, 255)

    elif ones > 0 and hundreds > 0:
        color = (0, 255, 0)

    elif ones > 0:
        color = (255, 255, 0)

    elif tens > 0:
        color = (255, 0, 0)

    elif hundreds > 0:
        color = (0, 0, 255)

    else:
        color = (0, 0, 0)

    cpx.pixels[0] = color