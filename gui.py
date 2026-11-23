import os
from pygame import mixer, _sdl2 as devicer
import sys
import main
from PySide6.QtWidgets import QApplication, QGridLayout, QLabel, QVBoxLayout, QListWidget, QPushButton, QWidget, QTabWidget, QHBoxLayout, QMainWindow, QSlider
import pygame._sdl2.audio as sdl2_audio
from PySide6.QtCore import Qt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

fd = BASE_DIR / "sounds"


def on_click(filename): # Guess what. Chicken butt. It will play the audio file when you click the button. Please do not touch it, it will implode on itself if you do.
    from main import audio_play
    file_path = os.path.join(fd, filename)
    audio_play(file_path)
def on_change(device_name):
    print("I did something")
    mixer.quit()
    mixer.init(devicename = device_name)
    print(device_name)
# Начало General
app = QApplication(sys.argv) # Basic Qt Design application, feel free to redact it if you're not afraid or you know how to work with Qt. DO NOT TRY TKINTER, REAL LIFE ADVICE.
tabs = QTabWidget()
tabs.setWindowTitle("SoundBoard")
page1 = QWidget()
mainlayout = QHBoxLayout(page1)
setbuttonlayout = QGridLayout()
setbuttonlayout2 = QHBoxLayout()
buttonlayout = QVBoxLayout()
label = QLabel("soundboard")
mainlayout.addWidget(label)
volume_label = QLabel("Volume: 50%")
mmasbtn = QPushButton("Make Me A Sandwich") # This is a button that will play the "Make Me A Sandwich" audio file. Please do not touch it, it will implode on itself if you do.
for file in os.listdir(fd):
    if file.endswith(".mp3") or file.endswith(".wav") or file.endswith(".ogg"): # as far as now, it only supports mp3, wav, and ogg files. If you want to add more formats, please let me know or DARE to do it yourself. I will not stop you, but I will not help you either.
        btn = QPushButton(file)
        buttonlayout.addWidget(btn)
        btn.clicked.connect(lambda checked=False, f=file: on_click(f))

stop_btn = QPushButton("Stop Audio")
stop_btn.clicked.connect(main.stop_audio)

pause_btn = QPushButton("Pause Audio")
pause_btn.clicked.connect(main.pause_audio)

play_btn = QPushButton("Play Audio")
play_btn.clicked.connect(main.resume_audio)

slider = QSlider(Qt.Orientation.Vertical)
slider.setRange(0, 100)
slider.setValue(50)

def on_volume_changed(value: int) -> None:
    volume_label.setText(f"Volume: {value}%")
slider.valueChanged.connect(on_volume_changed)
slider.valueChanged.connect(main.volume_changer)
setbuttonlayout2.addWidget(volume_label)
setbuttonlayout2.addWidget(slider)



setbuttonlayout.addWidget(stop_btn)
setbuttonlayout.addWidget(play_btn)
setbuttonlayout.addWidget(pause_btn)

mainlayout.addLayout(buttonlayout)
mainlayout.addLayout(setbuttonlayout)
mainlayout.addLayout(setbuttonlayout2)

tabs.addTab(page1, "General")
# Конец General

# Начало Settings
inputdevices = sdl2_audio.get_audio_device_names(False)
outdevices = sdl2_audio.get_audio_device_names(True)

page2 = QWidget()
audlay = QHBoxLayout(page2)

left_ins = QVBoxLayout()
right_out = QVBoxLayout()
for outdiodevice in inputdevices:
    rbtn = QPushButton(outdiodevice)
    right_out.addWidget(rbtn)
    rbtn.clicked.connect(lambda checked=False, f=outdiodevice: on_change(f))
audlay.addLayout(right_out)
# Конец Settings


tabs.addTab(page2, "Settings")

tabs.show()
app.exec()

