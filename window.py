import pygame

def create_window(width, height, name):
    pygame.init()
    window = pygame.display.set_mode((width, height))
    pygame.display.set_caption(name)
    return window

create_window(800, 600, "My Game Window")