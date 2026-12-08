from pygame import *
from window import create_window
from menu import create_menu
from pathlib import Path
import threading
from time import sleep as wait

running = True
window = create_window(800, 600, "QUIZZES SUPER ULTRA MEGA HIPER  D I V E R T I D O S  (E EDUCATIVOS) SOBRE PYGAME", (255, 231, 113))
dir = Path(__file__).resolve().parent

pyscotIDLE = image.load(str(dir / "Sprites" / "pyscotIDLE.bmp"))
pyscotIDLEsmall = transform.smoothscale_by(pyscotIDLE, 0.45)
pyscotTALK1 = image.load(str(dir / "Sprites" / "pyscotTALK1.bmp"))
pyscotTALK1small = transform.smoothscale_by(pyscotTALK1, 0.45)
pyscotTALK2 = image.load(str(dir / "Sprites" / "pyscotTALK2.bmp"))
pyscotTALK2small = transform.smoothscale_by(pyscotTALK2, 0.45)
background = image.load(str(dir / "Sprites" / "background.bmp"))
logo = image.load(str(dir / "Sprites" / "logo.bmp"))
logosmall = transform.smoothscale_by(logo, 0.5)
clock = time.Clock()
music = mixer.Sound(str(dir / "audios" / "music2.ogg"))
final = mixer.Sound(str(dir / "audios" / "final.ogg"))
start = mixer.Sound(str(dir / "audios" / "start.ogg"))

mixer.Channel(1).play(music, loops=-1)
mixer.Channel(0).set_volume(0.65)
mixer.Channel(1).set_volume(0.35)

init()

def startermenutest():
    dir = Path(__file__).resolve().parent
    filepath = dir / "audios" / "menu.ogg"
    trackthread = threading.Thread(target=track_audio)
    trackthread.start()
    result = create_menu(3, filepath, str(dir / "audios" / "menu.ogg"))
    return result

def track_audio():
    cursprite = True
    posneg = True
    while running:
        clock.tick(60)
        window.blit(background, (0, 0))
        window.blit(logosmall, (25, 0))
        if mixer.Channel(0).get_busy():
            if cursprite:
                window.blit(pyscotTALK1small, (0, 375))
            else:
                window.blit(pyscotTALK2small, (0, 375))
        else:
            window.blit(pyscotIDLEsmall, (0, 375))
        display.update((0, 375, pyscotIDLEsmall.get_width(), pyscotIDLEsmall.get_height()))
        display.flip()
        wait(0.05)
        cursprite = not cursprite

while running:
    display.flip()
    for evnt in event.get():
        if evnt.type == QUIT:
            running = False
    result = startermenutest()
    if result == 0 or result == 2:
        mixer.Channel(0).play(final)
        while mixer.Channel(0).get_busy():
            pass
        wait(0.25)
        running = False
    if result == 1:
        mixer.Channel(0).play(start)
        while mixer.Channel(0).get_busy():
            pass
        wait(0.25)
        # SELECIONAR QUIZ E DEPOIS OS TRECO TU SABE SAULO
