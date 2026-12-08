from pygame import *
from window import create_window
from menu import create_menu
from pathlib import Path
import threading
import random
import sys
from time import sleep as wait

running = True
window = create_window(800, 600, "QUIZZES SUPER ULTRA MEGA HIPER  D I V E R T I D O S  (E EDUCATIVOS) SOBRE PYGAME", (255, 231, 113))
dir = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent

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

init()
sd = {p.stem: mixer.Sound(str(p)) for p in (dir / "audios").glob("*.ogg")}
vo = mixer.Channel(0)
mu = mixer.Channel(1)
fx = mixer.Channel(2)
vo.set_volume(0.7)
mu.set_volume(0.25)
fx.set_volume(0.8)

def anim():
    cs = True
    while running:
        clock.tick(30)
        window.blit(background, (0, 0))
        window.blit(logosmall, (25, 0))
        if vo.get_busy():
            if cs:
                window.blit(pyscotTALK1small, (0, 375))
            else:
                window.blit(pyscotTALK2small, (0, 375))
        else:
            window.blit(pyscotIDLEsmall, (0, 375))
        display.update()
        cs = not cs

def tut():
    global running
    mu.stop()
    mu.set_volume(0.04)
    mu.play(sd["musicatutorial"], loops=-1)
    vo.stop()
    vo.play(sd["tutorialinicio"])
    wait(3)
    t = time.get_ticks()
    while time.get_ticks() - t < 2500:
        mu.set_volume(0.04 + (0.24 * ((time.get_ticks() - t) / 2500)))
        wait(0.03)
    mu.set_volume(0.28)
    while vo.get_busy():
        for e in event.get():
            if e.type == QUIT:
                running = False
                return
        wait(0.05)
    for n in ["tutorialjanela", "tutorialloop", "tutorialfps", "tutorialinput", "tutorialaudio"]:
        if not running:
            return
        vo.stop()
        vo.play(sd[n])
        while vo.get_busy():
            for e in event.get():
                if e.type == QUIT:
                    running = False
                    return
            wait(0.05)
    mu.fadeout(1000)
    while mu.get_busy():
        wait(0.05)
    fx.stop()
    fx.play(sd["tutorialfimtoque"])
    wait(0.5)
    vo.stop()
    vo.play(sd["tutorialfim"])
    while vo.get_busy() or fx.get_busy():
        for e in event.get():
            if e.type == QUIT:
                running = False
                return
        wait(0.05)

def qz():
    global running
    ml = ["musicaquiz1", "musicaquiz2", "musicaquiz3"]
    mu.stop()
    mu.set_volume(0.25)
    cm = random.choice(ml)
    mu.play(sd[cm], loops=-1)
    r = create_menu(2, sd["quizmenu"])
    if r != 1:
        mu.fadeout(1000)
        while mu.get_busy():
            wait(0.05)
        return
    mu.fadeout(700)
    while mu.get_busy():
        wait(0.05)
    cm = random.choice([x for x in ml if x != cm])
    mu.set_volume(0.25)
    mu.play(sd[cm], loops=-1)
    cr = [2, 3, 1, 2, 1, 2, 1, 1]
    ac = 0
    for i in range(8):
        if not running:
            return
        vo.stop()
        vo.play(sd["questao" + str(i + 1)])
        while vo.get_busy():
            for e in event.get():
                if e.type == QUIT:
                    running = False
                    return
            wait(0.05)
        ans = 0
        while ans == 0:
            for e in event.get():
                if e.type == QUIT:
                    running = False
                    return
                if e.type == KEYDOWN:
                    if e.key == K_1 or e.key == K_KP1:
                        ans = 1
                    if e.key == K_2 or e.key == K_KP2:
                        ans = 2
                    if e.key == K_3 or e.key == K_KP3:
                        ans = 3
                    if e.key == K_4 or e.key == K_KP4:
                        ans = 4
            wait(0.05)
        mu.fadeout(600)
        while mu.get_busy():
            wait(0.05)
        if ans == cr[i]:
            ac = ac + 1
            fx.stop()
            fx.play(sd["acertoutoque"])
            wait(0.5)
            vo.stop()
            vo.play(sd["acertou"])
            while vo.get_busy():
                wait(0.05)
        else:
            fx.stop()
            fx.play(sd["erroutoque"])
            wait(0.5)
            vo.stop()
            vo.play(sd["errou"])
            while vo.get_busy():
                wait(0.05)
            vo.stop()
            vo.play(sd["correta" + "abcd"[cr[i] - 1]])
            while vo.get_busy():
                wait(0.05)
        if i < 7:
            cm = random.choice([x for x in ml if x != cm])
            mu.set_volume(0.25)
            mu.play(sd[cm], loops=-1)
    fx.stop()
    fx.play(sd["quizfimtoque"])
    vo.stop()
    vo.play(sd["quizfim"])
    while vo.get_busy() or fx.get_busy():
        wait(0.05)
    vo.stop()
    vo.play(sd["acertounada" if ac == 0 else "acertou" + str(ac)])
    while vo.get_busy():
        wait(0.05)
    if ac >= 8:
        fx.stop()
        fx.play(sd["palmasacertatudo"])
    elif ac >= 5:
        fx.stop()
        fx.play(sd["palmasacerta5"])
    elif ac >= 3:
        fx.stop()
        fx.play(sd["palmasacerta3"])
    while fx.get_busy():
        wait(0.05)

threading.Thread(target=anim, daemon=True).start()
mu.play(sd["music2"], loops=-1)

while running:
    for evnt in event.get():
        if evnt.type == QUIT:
            running = False
    if not running:
        break
    if not mu.get_busy():
        mu.set_volume(0.25)
        mu.play(sd["music2"], loops=-1)
    result = create_menu(3, sd["menu"])
    if result == 3 or result == 0:
        vo.stop()
        vo.play(sd["final"])
        while vo.get_busy():
            wait(0.05)
        wait(0.25)
        running = False
        break
    if result == 2:
        mu.fadeout(800)
        while mu.get_busy():
            wait(0.05)
        create_menu(1, sd["creditos"])
        continue
    if result == 1:
        g = create_menu(3, sd["start"])
        if g == 3 or g == 0:
            continue
        if g == 1:
            tut()
        if g == 2:
            qz()
