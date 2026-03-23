import sounddevice as sd

from tones import SINE_WAVE, SAWTOOTH_WAVE
from tones.mixer import Mixer

from pynput import keyboard

from sound_generator import play_note, my_notes, set_octave, play_chord, start_audio_stream

### the tkinter we can use to make a grafical interface
### but for now we ignore it and everything is in the command line

# from tkinter import *

# root = Tk()
# Label(root, text="Hello :)))) ").pack()
# root.mainloop()


def on_press(key):
    
    try:
        match key.char:
            case "q":
                try: 
                    play_note("c")
                except Exception as e:
                    print(f"Critical error in on_press {e}")
            case "w":
                play_note("d")
            case "e":
                play_note("e")
            case "r":
                play_note("f")
            case "t":
                play_note("g")
            case "z":
                play_note("a")
            case "u":
                play_note("b")
            case "y":
                set_octave(3)
            case "x":
                set_octave(4)
            case "c":
                set_octave(5)
            case "v":
                set_octave(6)
            case "b":
                set_octave(7)
            case "a":
                try:
                    play_chord("c","e","g")
                except Exception as e:
                    print(f"Critical error in on_press {e}")
            case "s":
                play_chord("g","b","d")
            case "d":
                play_chord("a","c#","e")
    except:
        return False



def main():
    print("#################################################")
    print("# ~ Hello and welcome to easy-keyboard-piano! ~ #")
    print("#################################################")
    print("\n")
    print("To play notes press: q, w, e, r, t, z, u")
    print("To play chords press: a, s, d")
    print("To change the octave press: y, x, c, v, b")
    print("To exit press any non letter button (e.g. space)")
    print("\n")

   
    audio_player = start_audio_stream()

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

    audio_player.stop()
    audio_player.close()
    

    print("\n")
    print(f"you have played the following notes: {my_notes}")
    print("\n")

    print("#################################################")
    print("# ~ ~ ~ Goodbye from easy-keyboard-piano! ~ ~ ~ #")
    print("#################################################")


if __name__ == "__main__":
    main()
