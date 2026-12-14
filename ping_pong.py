from pygame import *
import random

font.init()
font = font.Font(None, 35)

clock = time.Clock()
win_width = 700
win_height = 500
display.set_caption("gold - PING PONG")
win = display.set_mode((win_width, win_height))
background = transform.scale(image.load('BG.jpg'), (win_width, win_height))

speed_x = 3
speed_y = 3

ball = 'ball.png'
player1 = 'P1.png'
player2 = 'P2.png'

class GameSprite(sprite.Sprite):
 #конструктор класса
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
       #Вызываем конструктор класса (Sprite):
       sprite.Sprite.__init__(self)
       #каждый спрайт должен хранить свойство image - изображение
       self.image = transform.scale(image.load(player_image), (size_x, size_y))
       self.speed = player_speed
       #каждый спрайт должен хранить свойство rect - прямоугольник, в который он вписан
       self.rect = self.image.get_rect()
       self.rect.x = player_x
       self.rect.y = player_y

 #метод, отрисовывающий героя на окне
    def reset(self):
       win.blit(self.image, (self.rect.x, self.rect.y))

#класс главного игрока
class Player(GameSprite):
   #метод для управления спрайтом стрелками клавиатуры
    def update_R(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
           self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 80:
           self.rect.y += self.speed

    def update_L(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
           self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height - 80:
           self.rect.y += self.speed 

class Ball(GameSprite):
   #движение врага
    def update(self): 
        self.rect.x += self.speed
       #исчезает, если дойдет до края экрана
        if self.rect.x > win_height or self.rect.x < 0 :
           self.rect.x = 350
           self.rect.y = 250

finish = False
run = True
lose1 = font.render('P1 LOSE!', True, (180, 0, 0))
lose2 = font.render('P2 LOSE!', True, (180, 0, 0))

p1 = Player(player1, 0, 250, 50, 100, 5) 
p2 = Player(player2, 620, 250, 50, 100, 5)
ball = Ball(ball, 350, 250, 50, 50, 5)


while run:   
    for e in event.get():
        if e.type == QUIT:
            run = False    
    
    if not finish:
        win.blit(background, (0,0))

        #движение мяча
        p1.update_L() 
        p2.update_R()  
        ball.rect.x += speed_x
        ball.rect.y += speed_y

        if sprite.collide_rect(p1, ball) or sprite.collide_rect(p2, ball):
           speed_x *= -1
           speed_y *= 1
      
       #отталкивание
        if ball.rect.y > 450 or ball.rect.y < 0:
           speed_y *= -1


       #п1 проигрыш
        if ball.rect.x < 0:
           finish = True
           win.blit(lose1, (200, 200))
           game_over = True


       #п2 проигрыш
        if ball.rect.x > win_width:
           finish = True
           win.blit(lose2, (200, 200))
           game_over = True

        p1.reset()
        p2.reset()
        ball.reset()
    
    display.update()
    clock.tick(60)
