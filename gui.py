"""
AirSight — Wi-Fi Scanner GUI
MIT License
Developer note: This application is intended for authorized site surveys, asset inventory, and education. Do not use it to target or compromise systems you do not own or do not have explicit written permission to assess. The authors are not responsible for misuse.
"""
from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel
from PySide6.QtCore import Qt

class AirSightMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AirSight — Wi-Fi Scanner")
        self.setMinimumSize(900, 600)
        self.setStyleSheet(open("airsight/theme.qss").read())
        # Basic layout placeholder
        central = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Welcome to AirSight! GUI coming soon."))
        central.setLayout(layout)
        self.setCentralWidget(central)
