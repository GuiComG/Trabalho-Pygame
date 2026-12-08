from pygame import *

clk = time.Clock()

def create_menu(options, snd):
    mixer.Channel(0).stop()
    mixer.Channel(0).play(snd)
    while True:
        clk.tick(60)
        for evnt in event.get():
            if evnt.type == KEYDOWN:
                if evnt.key == K_1 and options >= 1:
                    return 1
                if evnt.key == K_2 and options >= 2:
                    return 2
                if evnt.key == K_3 and options >= 3:
                    return 3
                if evnt.key == K_4 and options >= 4:
                    return 4
                if evnt.key == K_5 and options == 5:
                    return 5
                if evnt.key == K_SPACE:
                    mixer.Channel(0).stop()
                    mixer.Channel(0).play(snd)
                if evnt.key == K_ESCAPE:
                    return 0
            if evnt.type == QUIT:
                return 0
