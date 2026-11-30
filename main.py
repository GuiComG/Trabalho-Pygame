from pygame import *
from window import create_window
from menu import create_menu
from pathlib import Path

running = True
window = create_window(800, 600, "Mudar depois", (255, 231, 113))
pylogo = image.load("pylogo.bmp")
init()

def startermenutest():
    dir = Path(__file__).resolve().parent
    filepath = dir / "testmenu.ogg"
    create_menu(3, filepath, "testmenu")

while running:
    window.blit(pylogo, (200, 100))
    display.flip()
    for evnt in event.get():
        if evnt.type == QUIT:
            running = False
        startermenutest()
        
