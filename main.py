import os # I know it doesn't serve any purpose but DO NOT touch it. I will be using it in the future.
from pygame import mixer, _sdl2 as devicer # Also this, DO NOT touch it. I will be using it in the future.
import pygame._sdl2.audio as sdl2_audio
import time
import sys
import configparser
import gui
deviciestname = 'Динамики (High Definition Audio Device)'
gui
mixer.init(devicename = deviciestname)    # Uses Voicemeeter input as default, you can adjust it to your own virtual audio device.

volume = 0.5

def audio_play(filename):
    if mixer.music.get_busy():
        mixer.music.stop()
        mixer.music.unload()
    mixer.music.load(filename) # Not sure, but it should load any audio file, if it doesn't, please let me know.
    mixer.music.play() # guess what it does. 
    print(f"Playing {filename}") # Alright so I can't guarantee that it will NOT implode on itself but if you do not touch folder paths, it should be fine.

def stop_audio():
    mixer.music.stop()
    mixer.music.unload()
    print("stop") # Should've delete it but for output purposes, I left it in. It will not implode on itself if you delete it.

def resume_audio():
    mixer.music.unpause()
    print("Resumed")

def pause_audio():
    mixer.music.pause()
    print("Paused")

def lower_volume():
    mixer.music.set_volume(volume - 0.1)

def turnup_volume():
    mixer.music.set_volume(volume + 0.1)
