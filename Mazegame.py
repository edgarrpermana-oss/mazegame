from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
    
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K-LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K-RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K-UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K-DOWN] and self.rect.y < win_height - 80:
            self.rect.y += self.speed
    
class Enemy(GameSprite):
    direction = "left"
    def update (self):
        if self.rect.x <= 479:
            self.direction = "right"
        if self.rect.x >= win_width - 85:
            self.direction = "left"
            
        if self.direction == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
            
class Wall(sprite.Sprite):
    def __init__(self, color1, color2, color3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color1 = color1
        self.color2 = color2
        self.color3 = color3
        self.width = wall_width
        self.height = wall_height
        
        self.image = Surface((self.width, self.height))
        self.image.fill((color1, color2, color3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
        
    def draw_wall(self):
        window.blit((self.image, self.rect.x, self.rect.y))
        
    
    
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Maze Game")
background = transform.scale(image.load("background.jpg"), (win_width, win_height))

player = Player('hero.png', 5, win_height, - 80, 4)
monster = Enemy('cyborg.png', win_width - 80, 280, 2)
final = GameSprite('treasure.png', win_width - 120, win_height - 80, 0)

w1 = Wall(178, 189, 126, 100, 20, 450, 10)
w1 = Wall(178, 189, 126, 100, 480, 350, 10)
w1 = Wall(178, 189, 126, 100, 20, 10, 380)

game = True
finish = False
clock = time.Clock()
FPS = 60

font.init()
font_obj = font.Font(None, 70)
win = font_obj.render('YOU WIN!!!!', True, (165, 87, 4))
lose = font_obj.render('YOU LOSER!!', True, (165, 87, 4))

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()
money = mixer.sound('money.ogg')
kick = mixer.sound('kick.ogg')

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
            
    if not finish:
        window.blit(background, (0,0))
        player.reset()
        enemy.reset()
        player.update()
        enemy.update()
        w1.draw_wall()
        w2.draw_Wall()
        w3.draw_wall()
        
    if sprite.collide_rect(player, monster) or sprite.collide_rect(player, w1) or sprite.collide_rect(player, w2) or sprite.collide_rect(player, w3):
        finish = True
        window.blit(Lose, (200,200))
        kick.play()
        
    if sprite.collide_rect(player, final):
        finish = True
        window.blit(win, (200,200))
        money.play()
             
    display.update()
    clock.tick(FPS)