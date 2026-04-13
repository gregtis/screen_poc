# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Screen POC** is a touchscreen demo app that plays video game music and displays a game character image when the screen is touched. It runs on a Raspberry Pi with no desktop environment, using pygame to render directly to the framebuffer.

## Stack

- **Language:** Python 3
- **Framework:** pygame (only dependency)
- **Target hardware:** Raspberry Pi + touchscreen display + speakers, no desktop environment

## Running the App

```bash
# Install dependency
pip install -r requirements.txt

# Run (sets SDL env vars for no-desktop operation, then launches src/app.py)
bash run.sh
```

## Assets

Before running, add these two files to the `assets/` folder:
- `assets/music.mp3` — audio track to play on touch
- `assets/character.png` — image to display on touch

The app will print a clear error and exit if either file is missing.

## No-Desktop Deployment

`run.sh` sets `SDL_VIDEODRIVER=kmsdrm`, which tells pygame/SDL2 to render via KMS/DRM directly — no X11 or Wayland needed. If `kmsdrm` doesn't work on a particular Pi OS version, try `fbcon` instead.

## App Logic

`src/app.py` runs a single pygame event loop:
- **Idle:** shows a "Touch the screen!" prompt
- **First touch:** displays the character image and starts looping the music
- **Second touch:** stops music and returns to idle
- **Escape key:** exits the app (useful during development)
