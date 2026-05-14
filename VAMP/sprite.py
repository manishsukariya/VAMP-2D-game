import pygame as pg
import os

class Sprite:
        def __init__(self, app, path, scale=(60, 60)):
                self.app = app
                self.scale = scale
                self.imgs = self.load_img(path)
                self.animation_time = 120
                self.last_update = pg.time.get_ticks()
                self.index = 0
                self.img = self.imgs[0]

        def load_img(self, path):
                im = []
                for nm in os.listdir(path):
                        img = pg.image.load(f"{path}/{nm}").convert_alpha()
                        img = pg.transform.scale(img, self.scale)
                        im.append(img)
                return im
        
        def animate(self):
                now = pg.time.get_ticks()
                if now - self.last_update > self.animation_time:
                        self.last_update = now
                        self.index =  (self.index + 1) % len(self.imgs)
                        self.img = self.imgs[self.index]