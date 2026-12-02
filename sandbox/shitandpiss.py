import sys
from PySide6.QtWidgets import (
    QApplication, QToolButton, QMenu, QWidgetAction,
    QSlider, QWidget, QHBoxLayout
)
from PySide6.QtCore import Qt

app = QApplication(sys.argv)

button = QToolButton()
button.setText("Меню")
button.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)

menu = QMenu()

# виджет, который хотим засунуть в меню
slider = QSlider(Qt.Orientation.Horizontal)
slider.setRange(0, 100)
slider.setValue(50)
slider.setFixedWidth(150)

# оборачиваем виджет в QWidgetAction
widget_action = QWidgetAction(menu)
widget_action.setDefaultWidget(slider)

menu.addAction(widget_action)
button.setMenu(menu)

button.show()
sys.exit(app.exec())