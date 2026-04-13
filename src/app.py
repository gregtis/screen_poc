import pygame
import sys
import os

# ---------------------------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------------------------

TITLE = "Screen POC"
BG_COLOR = (20, 20, 40)          # Dark blue background
TEXT_COLOR = (255, 255, 255)      # White text
PROMPT_TEXT = "Touch the screen!"

MUSIC_FILE = os.path.join("assets", "music.mp3")
IMAGE_FILE = os.path.join("assets", "character.png")

# ---------------------------------------------------------------------------
# ASSET CHECK — give a clear error if files are missing before pygame starts
# ---------------------------------------------------------------------------

missing = [f for f in (MUSIC_FILE, IMAGE_FILE) if not os.path.exists(f)]
if missing:
    print("ERROR: The following asset files are missing:")
    for f in missing:
        print(f"  {f}")
    print("\nAdd your files to the assets/ folder and try again.")
    sys.exit(1)

# ---------------------------------------------------------------------------
# SETUP
# ---------------------------------------------------------------------------

pygame.init()
pygame.mixer.init()

# Full-screen mode — takes over the entire display (works without a desktop)
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption(TITLE)

SCREEN_W, SCREEN_H = screen.get_size()

# Load a font for the prompt text
font = pygame.font.SysFont(None, 64)

# Load the character image and scale it to fit the screen
character_image = pygame.image.load(IMAGE_FILE).convert_alpha()
character_image = pygame.transform.scale(character_image, (SCREEN_W, SCREEN_H))

# ---------------------------------------------------------------------------
# STATE
# ---------------------------------------------------------------------------

# Tracks whether music/image is currently showing
is_playing = False

# ---------------------------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------------------------

def draw_idle_screen():
    """Show the prompt asking the user to touch the screen."""
    screen.fill(BG_COLOR)
    text_surface = font.render(PROMPT_TEXT, True, TEXT_COLOR)
    # Center the text on screen
    text_rect = text_surface.get_rect(center=(SCREEN_W // 2, SCREEN_H // 2))
    screen.blit(text_surface, text_rect)
    pygame.display.flip()

def start_playback():
    """Show the character image and start playing music."""
    screen.blit(character_image, (0, 0))
    pygame.display.flip()
    pygame.mixer.music.load(MUSIC_FILE)
    pygame.mixer.music.play(-1)  # -1 means loop indefinitely

def stop_playback():
    """Stop the music and return to the idle screen."""
    pygame.mixer.music.stop()
    draw_idle_screen()

# ---------------------------------------------------------------------------
# MAIN LOOP
# ---------------------------------------------------------------------------

draw_idle_screen()

while True:
    for event in pygame.event.get():

        # Quit if the window is closed or Escape is pressed
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()

        # Respond to touch or mouse click
        if event.type in (pygame.MOUSEBUTTONDOWN, pygame.FINGERDOWN):
            if not is_playing:
                start_playback()
                is_playing = True
            else:
                stop_playback()
                is_playing = False
