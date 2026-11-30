import pygame
import threading
import time

if not pygame.mixer.get_init():
    pygame.mixer.init()

pygame.mixer.set_num_channels(32)

_sounds = {}
_channels = {}
_fades = {}

def load(path, name=None):
    if name is None:
        name = path.split("/")[-1].split("\\")[-1].split(".")[0]
    _sounds[name] = pygame.mixer.Sound(path)
    return name

def play(name, volume=10, loop=False):
    if name not in _sounds:
        return
    _fades[name] = False
    sound = _sounds[name]
    vol = max(0.0, min(10.0, float(volume))) / 10.0
    sound.set_volume(vol)
    channel = sound.play(loops=(-1 if loop else 0))
    _channels[name] = channel

def set_volume(name, volume):
    if name in _sounds:
        _fades[name] = False
        vol = max(0.0, min(10.0, float(volume))) / 10.0
        _sounds[name].set_volume(vol)
        if name in _channels and _channels[name] is not None:
            _channels[name].set_volume(vol)

def stop(name):
    _fades[name] = False
    if name in _sounds:
        _sounds[name].stop()

def fadeout(name, time_ms=1000, target_volume=None):
    if name not in _sounds:
        return
    if target_volume is not None:
        target = time_ms
        duration = target_volume
    else:
        target = 0.0
        duration = time_ms
    _start_fade(name, target, duration, stop_at_zero=True)

def fadein(name, time_ms=1000, target_volume=None):
    if name not in _sounds:
        return
    if target_volume is not None:
        target = time_ms
        duration = target_volume
    else:
        target = 10.0
        duration = time_ms
    
    channel = _channels.get(name)
    if channel is None or not channel.get_busy():
        play(name, volume=0)

    _start_fade(name, target, duration, stop_at_zero=False)

def _start_fade(name, target_vol, time_ms, stop_at_zero):
    fade_id = time.time()
    _fades[name] = fade_id

    def _task():
        sound = _sounds[name]
        start_vol = sound.get_volume() * 10.0
        final_vol = max(0.0, min(10.0, float(target_vol)))
        
        if time_ms <= 0:
            vol_pg = final_vol / 10.0
            sound.set_volume(vol_pg)
            if stop_at_zero and final_vol == 0:
                sound.stop()
            return

        steps = max(1, int(time_ms / 20))
        interval = (time_ms / 1000.0) / steps
        diff = final_vol - start_vol

        for i in range(1, steps + 1):
            if _fades.get(name) != fade_id:
                return
            new_vol = start_vol + (diff * (i / steps))
            vol_pg = new_vol / 10.0
            sound.set_volume(vol_pg)
            if name in _channels and _channels[name] is not None:
                _channels[name].set_volume(vol_pg)
            time.sleep(interval)

        if _fades.get(name) == fade_id:
            vol_pg = final_vol / 10.0
            sound.set_volume(vol_pg)
            if stop_at_zero and final_vol <= 0.0:
                sound.stop()

    threading.Thread(target=_task, daemon=True).start()