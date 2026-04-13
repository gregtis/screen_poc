#!/bin/bash

# Set the display driver so pygame renders directly to the screen
# without needing a desktop environment.
#
# Use 'kmsdrm' on most modern Raspberry Pi OS installs.
# If that doesn't work, try: export SDL_VIDEODRIVER=fbcon
export SDL_VIDEODRIVER=kmsdrm

# Use the default audio device
export SDL_AUDIODRIVER=alsa

# Run the app from the project root so asset paths resolve correctly
cd "$(dirname "$0")"
python3 src/app.py
