import os
from pygame import mixer, _sdl2
import sys
import main
from main import stop_audio
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QAction, QIcon, QKeySequence
from PySide6.QtWidgets import (
    QApplication, 
    QGridLayout, 
    QLabel, 
    QVBoxLayout, 
    QPushButton, 
    QWidget, 
    QTabWidget, 
    QHBoxLayout, 
    QSlider, 
    QSizePolicy, 
    QToolButton,
    QMenu,
    QWidgetAction
    )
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

app = QApplication(sys.argv)
window = QWidget()
layout = QGridLayout()
window.setLayout(layout)
btnlayout = QVBoxLayout()
layout.addLayout(btnlayout,1,1)
class ButtonCreator():
    def __init__(self, label, chlayout, function, icon):
        self = QPushButton()
        chlayout.addWidget(self)
        self.setText(label)
        self.clicked.connect(function)
        self.setFixedSize(350, 30)
        self.setIcon(QIcon(icon))
for file in os.listdir(fd):
    ButtonCreator(file,layout,lambda checked=False, f=file: on_click(f),None)
stop_button = ButtonCreator(None,btnlayout,stop_audio,"C:/Users/densh/Documents/Python/stop.png")
window.show()
app.exec()