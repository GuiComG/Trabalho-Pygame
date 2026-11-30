from pygame import *
from window import create_window
running = True
window = create_window(800, 600, "Teste", (255, 231, 113))
init()
while running:
    display.flip()