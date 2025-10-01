# AirSight — Wi-Fi Scanner

**MIT License**

## Developer Note
> This application is intended for authorized site surveys, asset inventory, and education. Do not use it to target or compromise systems you do not own or do not have explicit written permission to assess. The authors are not responsible for misuse.

## Purpose
AirSight is a safe, read-only Wi-Fi scanner for Kali Linux. It performs passive network discovery and presents results in a hacker-themed GUI. **No offensive actions are possible.**

## Features
- Read-only Wi-Fi scanning (no packet injection, no attacks)
- Interface selection, scan interval, and filtering
- Hacker-themed GUI (black/neon green)
- Export results to CSV/JSON
- Job history and audit log
- Demo mode for UI testing
- Local OUI vendor lookup
- Legal/ethical warning and operator accountability

## Install (Kali Linux)
```sh
sudo apt update
sudo apt install python3-pip
pip install PySide6
```

## Usage
```sh
sudo python3 -m airsight
```
Or demo mode (no root):
```sh
python3 -m airsight.demo_mode
```

## Legal/Ethical Checklist
- [ ] I am authorized to scan these networks
- [ ] I have explicit written permission
- [ ] I will not attempt any attacks or intrusive actions
- [ ] I will log all actions and respect privacy
- [ ] I understand the risks and responsibilities

## Disclaimer
AirSight is for authorized use only. The authors are not responsible for misuse. Offensive features are strictly prohibited and not implemented.

## Files
- `airsight/` — main app
- `theme.qss` — hacker GUI theme
- `oui.json` — offline MAC vendor DB
- `sample_scan.txt` — demo scan data
- `tests/` — unit tests
- `run_demo.sh` — launch demo mode
