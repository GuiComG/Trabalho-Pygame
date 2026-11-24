from pygame import *


init()


def create_window(width, height, name, color=(255,255,255)):
    window = display.set_mode((width, height))
    display.set_caption(name)
    window.fill(color)
    return window
    
window = create_window(800, 600, "Jogo Quiz Resenha Pygame", (255, 231, 113))
running = True
while running:
    for e in event.get():
        display.update()
        if e.type == QUIT:
            quit()
            running = False