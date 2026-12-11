# FLORA 2.0 — REBIRTH
A gesture-controlled procedural art experience. Requires Windows 64-bit Python 3.12 and, for GPU mode, OpenGL 3.3 drivers.

## Launch
Extract the archive and double-click `launch.bat`. It creates a local virtual environment and installs pinned dependencies. Alternatively run:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe main.py
```

Use `main.py --mouse` for camera-free startup or `main.py --safe --mouse` for software rendering. Camera input is processed locally. No recording or network upload is implemented. Camera stays open after switching to mouse until exit.

## Controls
1–5 select scenes; T cycles palettes; M switches input; H hides/shows HUD; Q toggles 30/60 FPS cap; Esc exits. Click the HUD controls as an alternative. Move your hand or mouse to steer, open palm to bloom, pinch or hold left mouse to gather light. Two hands change scale.

## Architecture
`app.py` coordinates lifecycle; `graphics.py` handles GPU drawing and HUD compositing; `assets/shaders/scene.frag` implements five procedural scenes; `interaction.py` smooths input; `tracking.py` runs the camera worker; `interface.py` implements HUD; `flower.py`, `particles.py`, `physics.py`, `config.py` support software fallback.

## Validation and limitations
Run `python -m unittest discover -s tests`. GPU driver, dependency installation and webcam behavior must be tested on the target PC. Safe mode shows the original flower regardless of selected scene and maps palettes to the original three. Quality changes the frame cap, not resolution. Ecosystem is a procedural multi-flower composition, not a growth simulation. No audio or calibration yet. See CHANGELOG.md.
