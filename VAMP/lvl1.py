import pygame as pg
from sprite import *
import time

class Lvl1:
        def __init__(self, app):
                self.app = app
                self.player = self.app.player
                self.floor_rect = [pg.Rect(0, 500, 400, 200), pg.Rect(500, 500, 200, 200), pg.Rect(1200, 500, 400, 200), pg.Rect(700, 900, 100, 50), pg.Rect(800, 600, 100, 50), pg.Rect(0, 550, 100, 50), pg.Rect(400, 500, 800, 400)]
                self.anim_speed = 0.5
                self.t1 = 300
                self.t2 = 340
                self.t3 = 600
                self.trigger1 = False
                self.trigger2 = False
                self.trigger3 = 0
                self.trigger4 = False
                self.trigger5 = False
                self.door_ = Sprite(self.app, "resources/door", (70, 100))
                self.door = pg.Rect(1215, 400, 70, 100)
                self.door_img = pg.image.load("resources/door/door1.png").convert_alpha()
                self.door_img = pg.transform.scale(self.door_img, (70, 100))
                self.door_anim_done = False
                self.door_start = None
                
        def update(self):
                if not self.door_anim_done:
                        self.floors()
                        self.trolls()
                        self.plat()
                return self.finish()




        def floors(self):
                for rect in self.floor_rect:
                        pg.draw.rect(self.app.screen, "black", rect)


        def finish(self):
                img = self.door_.imgs[self.door_.index]
                self.app.screen.blit(img, (self.door.x, self.door.y))

                if self.player.player.colliderect(self.door) and not self.door_anim_done:
                        self.door_anim_done = True
                        self.door_start = pg.time.get_ticks()
                        self.player.x = 2000
                        self.player.y = 2000

                if self.door_anim_done:
                        self.door_.animate()

                        if self.door_.index == len(self.door_.imgs) - 1:
                                return True

                return False




        def trigger(self):
                if self.trigger1:
                        self.t1 = -1
                        return True
                
                if self.trigger2:
                        self.t2 = -1
                        return True
                
                if self.trigger4:
                        self.t3 = -1
                        return True
                
                if self.trigger5:
                        self.t5 = -1
                        self.on_it = True
                        return True
                
                return False
                        

        def trolls(self):
                if not self.trigger5:
                        if ((self.player.y + self.player.height) > (self.floor_rect[5].top - 10)) or self.player.player.colliderect(self.floor_rect[5]):
                                self.trigger5 = True

                if self.player.x > self.t1:
                        self.trigger1 = True

                        if self.trigger():
                                if not self.floor_rect[6].x >= 700:
                                        self.floor_rect[6].x += self.anim_speed * 10
                                else:
                                        self.trigger1 = False

                if self.player.x > self.t3:
                        self.trigger4 = True
                        if self.trigger():
                                if not self.floor_rect[6].x >= 1300:
                                        self.floor_rect[6].x += self.anim_speed * 10
                                else:
                                        self.trigger4 = False

                if self.player.x >= self.t2:
                        self.trigger2 = True

                        if self.trigger():
                                if self.floor_rect[1].y < 710:
                                        self.floor_rect[1].y += self.anim_speed * 10

                                if self.floor_rect[1].y >= 710:
                                        if not self.floor_rect[4].x == 500:
                                                self.floor_rect[4].x -= self.anim_speed * 10
                                        else:
                                                self.trigger2 = False


                if self.floor_rect[4].x <= 500 and self.trigger5:

                        if self.trigger():
                                if  not self.floor_rect[5].x > 900:
                                        self.floor_rect[5].x += self.anim_speed * 5
                                else:
                                        self.trigger5 = False

        def plat(self):
                player_on_plat = (
                        (self.player.y + self.player.height <= self.floor_rect[3].top + 10) and
                        (self.player.x + self.player.width > self.floor_rect[3].left) and
                        (self.player.x < self.floor_rect[3].right) and
                        self.player.move_y >= 0
)
                if self.floor_rect[5].x >= 900:
                        if self.trigger3 == 1:
                                if self.floor_rect[3].y < 600:
                                        self.floor_rect[3].y += self.anim_speed * 4
                                        if self.player.player.colliderect(self.floor_rect[3]) or self.player.down_jump():
                                                self.player.can_jump = True
                                                
                                else:
                                        self.trigger3 = 0

                        else:
                                if self.floor_rect[3].y > 300:
                                        self.floor_rect[3].y -= self.anim_speed * 4

                                else:
                                        if self.player.player.colliderect(self.floor_rect[3]) or player_on_plat and not self.floor_rect[3].x >= 1900:
                                                if self.floor_rect[3].y <= 310:
                                                        self.trigger3 = 2

                                                if self.trigger3 == 2:
                                                        if not self.floor_rect[3].x >= 1900:
                                                                self.floor_rect[3].x += self.anim_speed * 10                        

                                        else:
                                                self.trigger3 = 1