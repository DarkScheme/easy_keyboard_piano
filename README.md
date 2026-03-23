# easy_keyboard_piano

## Motivation
This is just to play around with sound generation in Python. I wanted to test out different sound libraries and make a very primitive "keyboard piano", especially one that can play chords by pressing a single button.
This is purely for educational purposes and fun, it is not a serious attempt to create a real product.

## Requirements
I used the following libraries:
- [sounddevice](https://pypi.org/project/sounddevice/)
- [tones](https://pypi.org/project/tones/)
- [pynput](https://pypi.org/project/pynput/)

Also Python 3.13, but this should run on 3.7 and higher

## To Do List
This version is just a mockup version and there are many features which I plan to implement and will maybe do so in the future (or maybe not)
- adding "on_release". Currently the notes are played on button press for 0.5 seconds and 3 seconds for chords. Note should stop playing on button release (this is actually the main feature to make it a rather "useful piano")
- adding custom key bindings. Currently the key bindings are fixed.
- adding graphical UI
- adding vibrato possibilities
- adding effects like sawtooth, ...
