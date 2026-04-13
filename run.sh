#!/bin/bash

# Use the default audio device
export SDL_AUDIODRIVER=alsa

# Run the app from the project root so asset paths resolve correctly
cd "$(dirname "$0")"

# Print diagnostic info to help debug display issues
echo "--- Display Diagnostics ---"
echo "DRI devices:"; ls /dev/dri/ 2>/dev/null || echo "  none found"
echo "Framebuffer:"; ls /dev/fb* 2>/dev/null || echo "  none found"
echo "Groups: $(groups)"
echo "---------------------------"

# Try kmsdrm first (modern Pi OS), fall back to fbcon (older Pi OS)
echo "Trying kmsdrm display driver..."
SDL_VIDEODRIVER=kmsdrm python3 src/app.py
EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo "kmsdrm failed, trying fbcon..."
    SDL_VIDEODRIVER=fbcon python3 src/app.py
fi
