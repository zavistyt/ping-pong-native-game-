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
   def update(self):
       keys = key.get_pressed()
       if keys[K_LEFT] and self.rect.y > 5:
           self.rect.y -= self.speed
       if keys[K_RIGHT] and self.rect.y < win_height - 80:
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


while run:   
    if not finish:
        win.blit(background,(0,0))

    clock.tick(60)
    time.delay(50)
