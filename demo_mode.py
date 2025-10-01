"""
Demo mode for AirSight — Wi-Fi Scanner
MIT License
Developer note: This application is intended for authorized site surveys, asset inventory, and education. Do not use it to target or compromise systems you do not own or do not have explicit written permission to assess. The authors are not responsible for misuse.
"""
import os
from airsight.scanner import WiFiScanner

def load_sample_scan():
    with open(os.path.join(os.path.dirname(__file__), "sample_scan.txt"), "r") as f:
        return f.read()

def get_demo_networks():
    scanner = WiFiScanner(interface="demo0")
    return scanner.parse_iwlist_scan(load_sample_scan())
