from key_bindings import Notes

import sounddevice as sd
import queue
import numpy as np

from tones import SINE_WAVE, SAWTOOTH_WAVE
from tones.mixer import Mixer

my_notes = []
octave = 5 # default
duration = 5.5 
mixer = Mixer(44100, 0.5)
audio_queue = queue.Queue()
current_samples = np.zeros((0, 2))



def callback(outdata, frames, time, status):
    
    global current_samples
    if status:
        print(status)
    
    while not audio_queue.empty(): # checks for new samples to add to buffer
        new_data = audio_queue.get_nowait()
        diff = len(new_data) - len(current_samples)

        # this is to play more notes and chords at the same time
        if diff > 0:
            current_samples = np.pad(current_samples, ((0, diff), (0, 0)))
        elif diff < 0:
            new_data = np.pad(new_data, ((0, abs(diff)), (0, 0)))
        current_samples = current_samples + new_data 

    if current_samples.shape[0] >= frames:
        outdata[:] = current_samples[:frames]
        current_samples = current_samples[frames:] # removes the played part
    else:
        outdata[:current_samples.shape[0]] = current_samples
        outdata[current_samples.shape[0]:] = 0
        current_samples = np.zeros((0, 2))


def set_octave(num):
    global octave 
    octave = num

def play_note(note):
    global mixer
    mixer = Mixer(44100, 0.5)
    track_id = 0
    mixer.create_track(track_id, SINE_WAVE, vibrato_frequency=0.0)
    mixer.add_note(track_id, note=note, octave=octave, duration=0.5, endnote=note, attack=0.2)
    samples_o = mixer.mix()
    samples = np.array(samples_o)
    
    my_notes.append((note, octave))
    
    # out1 = sd.Stream(channels=2, callback=callback, device=0)
    # with out1:
    #     sd.play(samples, 44100)

    if samples.ndim == 1:
        samples = np.column_stack((samples, samples))

    samples = samples.astype(np.float32)
    audio_queue.put(samples)
    

def play_chord(ch1, ch2, ch3):
    global mixer
    mixer = Mixer(44100, 0.5)
    #base_id = len(mixer.tracks)
    # for i, note in enumerate([ch1, ch2, ch3]):
    #     mixer.create_track(base_id + i, SINE_WAVE, vibrato_frequency=0.0)
    #     mixer.add_note(base_id + i, note=note, octave=octave, duration=3)    
    mixer.create_track(1, SINE_WAVE, vibrato_frequency=0.0)
    mixer.create_track(2, SINE_WAVE, vibrato_frequency=0.0)
    mixer.create_track(3, SINE_WAVE, vibrato_frequency=0.0)
    mixer.add_note(1, note=ch1, octave=octave, duration=3, endnote=ch1, attack=0.0)
    mixer.add_note(2, note=ch2, octave=octave, duration=3, endnote=ch2, attack=0.0)
    mixer.add_note(3, note=ch3, octave=octave, duration=3, endnote=ch3, attack=0.0)
    samples_o = mixer.mix()
    samples = np.array(samples_o)

    if samples.ndim == 1:
        samples = np.column_stack((samples, samples))

    samples = samples.astype(np.float32)

    audio_queue.put(samples)
    # out2 = sd.Stream(channels=2, callback=callback, device=0)
    # with out2:
    #     sd.play(samples, 44100)

    #sd.play(samples, 44100) 

def start_audio_stream():
    stream = sd.OutputStream(channels=2, callback=callback, samplerate=44100)
    stream.start()
    return stream

    # with sd.OutputStream(channels=2, callback=callback, device=0, samplerate=44100):
    #     while True:
    #         sd.sleep(100)
    
