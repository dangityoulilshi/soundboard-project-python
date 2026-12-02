from pygame import mixer, _sdl2 as devicer # Also this, DO NOT touch it. I will be using it in the future.
import pygame._sdl2.audio as sdl2_audio
import gui
gui
mixer.init()    # Uses Voicemeeter input as default, you can adjust it to your own virtual audio device.

# --- Base Functions --- #

# Audio load and play

def audio_play(filename):
    try:
        if mixer.music.get_busy():
            mixer.music.stop()
            mixer.music.unload()
        mixer.music.load(filename) # Not sure, but it should load any audio file, if it doesn't, please let me know.
        mixer.music.play() # guess what it does. 
        print(f"Playing {filename}") # Alright so I can't guarantee that it will NOT implode on itself but if you do not touch folder paths, it should be fine.
    except Exception as e:
        print(f"We're FUCKED: {e}, GOD SAVE US")

# Completely stoppin audio

def stop_audio():
    mixer.music.stop()
    mixer.music.unload()
    print("stop") # Should've delete it but for output purposes, I left it in. It will not implode on itself if you delete it.

# Resuming paused audio

def resume_audio():
    mixer.music.unpause()
    print("Resumed")

# Pausing audio

def pause_audio():
    mixer.music.pause()
    print("Paused")

def volume_changer(raw_value: int) -> None:
    volume = raw_value / 100.0
    mixer.music.set_volume(volume)