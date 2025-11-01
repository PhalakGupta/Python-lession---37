import math
import random

import pygame
from pygame import mixer

#Intialize the pygame
pygame.init()

#create the screen
screen = pygame.image.load('bg.png')

#Sound
mixer.music.load("background.wav")
mixer.music.play(-1)

#caption and icon
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

#player
playerImg = pygame.image.load('player.png')
playerX = 370
playerY = 380
playerX_change = 0

#enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(50, 50))
    enemyX_change.append(4)
    enemyY_change.append(40)

#Bullet

# Ready - You can't see the bullet on the screen
#Fire - The bullet is currently moving

bulletImg = pygame.image.load('bullet.png')
bulletX = 0
bulletY = 380
bulletX_change = 0
bulletY_change = 10
bullet_state = "ready"

#Score

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)

textX = 10
textY =10

#Game over
over_font = pygame.font.Font('freesansbold.ttf', 64)