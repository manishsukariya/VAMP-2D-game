import pygame as pg
import sys
from player import *
from lvl1 import *

class Game:
    def __init__(self):
        pg.init()
        self.screen = pg.display.set_mode((1300, 700))
        pg.display.set_caption("VAMP")
        self.new_game()


        self.wind()
        self.game_won = False



    def new_game(self):
        self.player = Player(self)
        self.l1 = Lvl1(self)

    def update(self):
        self.player.update()
        self.l1.update()

    def wind(self):
        clock = pg.time.Clock()
        clock.tick(60)
        running = True
        while running:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    running = False
                
                self.player.handleEvents([event])
            
            self.screen.fill("#FFC800")
            win = self.l1.finish()

            if not win:
                font = pg.font.Font(None, 180)
                text = font.render("VAMPS", True, (0, 0, 0))
                self.screen.blit(text, (200, 150))
            else:
                font = pg.font.Font(None, 180)
                text = font.render("YOU WON !!!", True, (0, 0, 0))
                self.screen.blit(text, (200, 150))
                pg.display.flip()
                pg.time.delay(2000)
                pg.quit()
                sys.exit()


            self.gravity()
            self.update()
            pg.display.flip()
            clock.tick(60)

        pg.quit()
        sys.exit()



    def gravity(self):
        GRAVITY = 1
        MAX_FALL = 12
        self.can_jump = False

        player = self.player
        player.move_y += GRAVITY
        if player.move_y > MAX_FALL:
            player.move_y = MAX_FALL

        player.y += player.move_y
        player.player.topleft = (player.x, player.y)

        grounded = False

        for rect in self.l1.floor_rect:

            above = (player.y + player.height) <= (rect.top + 10)

            if above and player.player.colliderect(rect) and player.move_y >= 0:
                player.y = rect.top - player.height
                player.move_y = 0
                player.player.topleft = (player.x, player.y)
                grounded = True
                player.can_jump = True        
                return
            
        self.player.can_jump = grounded

if __name__ == "__main__":
    Game()
