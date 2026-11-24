from pygame import *


init()


def create_window(width, height, name, color=(255,255,255)):
    window = display.set_mode((width, height))
    display.set_caption(name)
    window.fill(color)
    return window
    
# Cor de janela recomendado: (255, 231, 113)