# Screen POC

A touchscreen demo app that plays video game music and shows game characters when the screen is touched. Runs on a Raspberry Pi without a desktop environment.

## Hardware Requirements

- Raspberry Pi (any model with GPIO/USB)
- Touchscreen display
- Speakers or audio output

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
bash run.sh
```

## Assets

Place your files in the `assets/` folder:
- `assets/music.mp3` — audio track to play on touch
- `assets/character.png` — image to display on touch

Placeholder files are included so the app runs out of the box.

---

## Git & GitHub Workflow

### First-time setup (do this once)

```bash
# Initialize git (already done if you cloned this repo)
git init

# Connect to your GitHub repo
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# Stage all files and make your first commit
git add .
git commit -m "initial commit"

# Push to GitHub
git push -u origin main
```

### Ongoing workflow

```bash
# Pull latest changes before you start working
git pull

# After making changes, stage and commit
git add .
git commit -m "describe what you changed"

# Push your changes
git push
```
