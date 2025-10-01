"""
AirSight — Wi-Fi Scanner
MIT License
Developer note: This application is intended for authorized site surveys, asset inventory, and education. Do not use it to target or compromise systems you do not own or do not have explicit written permission to assess. The authors are not responsible for misuse.
"""
import sys
import os
import json
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from airsight.gui import AirSightMainWindow

def main():
    app = QApplication(sys.argv)
    # First-run warning
    settings_path = os.path.expanduser("~/.airsight_settings.json")
    acked = False
    if os.path.exists(settings_path):
        try:
            with open(settings_path, "r") as f:
                settings = json.load(f)
                acked = settings.get("acknowledged", False)
        except Exception:
            acked = False
    if not acked:
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle("Legal/Ethical Notice")
        msg.setText("You must only scan networks you own or have permission to scan. Do not perform attacks.")
        msg.setInformativeText("Click ACK to continue.")
        msg.setStandardButtons(QMessageBox.Ok)
        ret = msg.exec()
        if ret == QMessageBox.Ok:
            with open(settings_path, "w") as f:
                json.dump({"acknowledged": True}, f)
        else:
            sys.exit(0)
    window = AirSightMainWindow()
    window.show()
    sys.exit(app.exec())
