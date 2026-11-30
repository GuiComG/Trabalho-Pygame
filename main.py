from pygame import *
from window import create_window
from input import create_menu
running = True
window = create_window(800, 600, "Mudar depois", (255, 231, 113))
pylogo = image.load("pylogo.bmp")
init()
while running:
    window.blit(pylogo, (200, 100))
    display.flip()
    for evnt in event.get():
        if evnt.type == QUIT:
            running = False
