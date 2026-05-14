import pygame as pg
from sprite import *
import lvl1 

class Player:
    def __init__(self, app):
        self.app = app
        self.x, self.y = 100, 400
        self.height = 80
        self.width = 60
        self.speed = 5
        self.move_x = 0
        self.move_y = 0
        self.rect_old = None
        self.r_pressed = False
        self.l_pressed = False
        self.can_jump = False
        self.dir = "right"
        self.forw = False
        self.back = False
        self.ajump = False
        self.idle = Sprite(self.app, "resources/idle", (60, 80))
        self.jump = Sprite(self.app, "resources/jump", (60, 80))
        self.walk = Sprite(self.app, "resources/walk", (60, 80))
        self.idle_back = Sprite(self.app, "resources/idle", (60, 80))
        self.idle_back.imgs = [pg.transform.flip(img,True,False) for img in self.idle_back.imgs]
        self.walk_back = Sprite(self.app, "resources/walk", (60, 80))
        self.walk_back.imgs = [pg.transform.flip(img,True,False) for img in self.walk_back.imgs]
        self.jump_back = Sprite(self.app, "resources/jump", (60, 80))
        self.jump_back.imgs = [pg.transform.flip(img,True,False) for img in self.jump_back.imgs]
        self.current = self.idle
        self.platform_last_pos = {}
        self.player = pg.Rect(0, 0, self.width, self.height)

    def update(self):
        self.handleEvents(pg.event.get())
        self.movement()
        self.move_on_rect()
        self.on_move_rect()
        self.animation()
        self.drawPlayer()

    def handleEvents(self, events):
        for event in events:
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_RIGHT or event.key == pg.K_d:
                    self.r_pressed = True
                elif event.key == pg.K_LEFT or event.key == pg.K_a:
                    self.l_pressed = True
                elif event.key == pg.K_UP or event.key == pg.K_SPACE:
                    if self.can_jump:
                        self.move_y = -12
                        self.can_jump = False
                        self.ajump = True

            elif event.type == pg.KEYUP:
                if event.key == pg.K_RIGHT or event.key == pg.K_d:
                    self.r_pressed = False

                elif event.key == pg.K_LEFT or event.key == pg.K_a:
                    self.l_pressed = False

        if self.r_pressed and not self.l_pressed:
            self.move_x = 1
            self.dir = "right"
            self.forw = True
            self.back = False

        elif self.l_pressed and not self.r_pressed:
            self.move_x = -1
            self.dir = "left"
            self.back = True
            self.forw = False

        else:
            self.move_x = 0
            self.forw = False
            self.back = False

    def movement(self):
        self.x += self.move_x * self.speed
        self.player.topleft = (self.x, self.y)

        if self.y < 0 or self.y + self.height > 700 or self.x < 0 or self.x + self.width > 1300:
            self.app.new_game()
            return

        if self.move_y == 0 and self.can_jump and not self.forw and not self.back:
            self.ajump = False

        for rect in self.app.l1.floor_rect:
            if self.player.colliderect(rect):
                dx = min(self.player.right - rect.left, rect.right - self.player.left)
                dy = min(self.player.bottom - rect.top, rect.bottom - self.player.top)

                if abs(dx) < abs(dy):
                    if self.player.bottom > rect.top + 5:
                        if self.x < rect.x:
                            self.x = rect.left - self.width
                        else:
                            self.x = rect.right

                        self.player.topleft = (self.x, self.y)


                else:
                    if self.y < rect.y and self.move_y >= 0:
                        self.y = rect.top - self.height
                        self.move_y = 0
                        self.can_jump = True
                        self.ajump = False

                        self.rect_old = self.app.l1.floor_rect.index(rect)
                        self.platform_last_pos[self.rect_old] = rect.x
                        
                        self.current = self.walk if self.forw or self.back else self.idle

                        
                    elif self.y > rect.y:
                        self.y = rect.bottom
                        self.move_y = 2

                    self.player.topleft = (self.x, self.y)

        self.player.topleft = (self.x, self.y)
                
    def down_jump(self):
        for rect in self.app.l1.floor_rect:
            if abs((self.y + self.height) - rect.top) <= 5 and (self.x + self.width > rect.left and self.x < rect.right) and abs(self.move_y) >= 0:
                return True
        return False
    
    def on_move_rect(self):
        if self.rect_old is not None:       
            return

        rects = self.app.l1.floor_rect

        for i, rect in enumerate(rects):
            landing = (self.move_y >= 0) and abs(self.player.bottom - rect.top) <= 3
            overlap = (self.x + self.width > rect.left) and (self.x < rect.right)

            if landing and overlap:
                self.rect_old = i
                self.platform_last_pos[i] = rect.x
                return

    def move_on_rect(self):
        if self.rect_old is None: 
            return

        rect = self.app.l1.floor_rect[self.rect_old]

        still_on = abs(self.player.bottom - rect.top) <= 3 and \
                (self.x + self.width > rect.left and self.x < rect.right)

        if still_on:
            dx = rect.x - self.platform_last_pos[self.rect_old]
            self.x += dx                             
            self.platform_last_pos[self.rect_old] = rect.x
        else:
            self.rect_old = None                     

        self.player.topleft = (self.x, self.y)



    def animation(self):
            if self.dir == "right":
                if not self.down_jump():
                    self.current = self.jump
                elif self.forw:
                    self.current = self.walk
                else:
                    self.current = self.idle
            else:
                if not self.down_jump():
                    self.current = self.jump_back
                elif self.back:
                    self.current = self.walk_back
                else:
                    self.current = self.idle_back

            self.current.animate()

    def drawPlayer(self):
        self.img = self.current.img
        if not self.app.l1.finish():

            self.app.screen.blit(self.img, (self.x, self.y))
        

