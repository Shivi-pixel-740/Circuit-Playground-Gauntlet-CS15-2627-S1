"""Task Overview:
Whenever user presses either the A or B buttons:
    - A tune for a nursery rhyme of your choice plays note by note using play_tone()
    - You may look up the notes needed for this to work.
    - Additionally, you may choose to play a different, non-nursery rhyme song. It just so happens that nursery rhymes are typically short and simple.
"""
from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.1
melody = [262, 262, 392, 392, 440, 440, 392]

def play_song():
    for note in melody:
        cpx.play_tone(note, 0.5)

while True:
    if cpx.button_a:
        cpx.pixels.fill((0, 0, 255))
        play_song()
        cpx.pixels.fill((0, 0, 0))

    if cpx.button_b:
        cpx.pixels.fill((128, 0, 255))
        play_song()
        cpx.pixels.fill((0, 0, 0))
